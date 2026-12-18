"""Dark product-studio rig + look audit for an existing .blend. Headless only:

  blender -b scene.blend --python studio_rig.py -- [--subject OBJ] [--audit-only] [--engine eevee|cycles]
         [--save /abs/out.blend] [--render /abs/still.png --percent 25]

What it does (sizes scale to the subject's bounding box, so it works for a ring or a soundbar):
- Studio: inward-facing cylinder backdrop + glossy dark floor, world almost black (0.004).
- Lights: area key (front-side, high), cool rim left, warm rim right, big top softbox.
- Softbox STRIPS: emissive planes hidden from camera and shadows, so chrome/glass/steel have
  something bright to reflect. Without them polished metal and glass read as black.
- Look: AgX view transform, "AgX - Medium High Contrast", 16-bit PNG.
- Fixes (and reports) every transmissive material: use_raytrace_refraction=True + DITHERED for EEVEE.
- Sets transmission_factor=0 on lights (lights behind glass made speckles on screens in real work).
- Audit prints AUDIT lines: glass without raytrace refraction, metals with roughness < 0.03 (mirror, aliasing),
  uniform roughness everywhere, missing raytracing, Filmic/Standard view transform.
Existing objects named STU_* are replaced; nothing else in the file is changed.
"""
import bpy, sys, math, os, argparse
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("--subject", default=""); ap.add_argument("--audit-only", action="store_true")
ap.add_argument("--engine", default="eevee", choices=["eevee", "cycles"])
ap.add_argument("--save", default=""); ap.add_argument("--render", default="")
ap.add_argument("--percent", type=int, default=25)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene


def principled(m):
    return next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if m.use_nodes and m.node_tree else None


# ---------- audit + glass fix ----------
roughs = []
for m in bpy.data.materials:
    b = principled(m)
    if not b:
        continue
    tr = b.inputs["Transmission Weight"].default_value
    met = b.inputs["Metallic"].default_value; ro = b.inputs["Roughness"].default_value
    roughs.append(round(ro, 2))
    if tr > 0.0:
        if not m.use_raytrace_refraction or m.surface_render_method != "DITHERED":
            print(f"AUDIT glass '{m.name}': raytrace refraction was off (renders dark/opaque in EEVEE)"
                  + ("" if a.audit_only else " -> fixed"))
            if not a.audit_only:
                m.use_raytrace_refraction = True; m.surface_render_method = "DITHERED"
    if met > 0.5 and ro < 0.03 and not b.inputs["Roughness"].is_linked:
        print(f"AUDIT metal '{m.name}': roughness {ro:.3f} is a perfect mirror; real metal 0.08-0.3 reads richer")
if roughs and len(set(roughs)) <= 2 and len(roughs) > 3:
    print("AUDIT all materials share 1-2 roughness values: looks CG. Vary roughness and add micro-texture")
if sc.view_settings.view_transform != "AgX":
    print(f"AUDIT view transform is {sc.view_settings.view_transform}; product work here uses AgX")
if sc.render.engine == "BLENDER_EEVEE" and not sc.eevee.use_raytracing:
    print("AUDIT EEVEE raytracing is off: no glossy reflections or refraction")
if a.audit_only:
    print("AUDIT done"); sys.exit(0)

# ---------- subject bounds ----------
objs = [bpy.data.objects[a.subject]] if a.subject else [o for o in sc.objects if o.type == "MESH" and not o.name.startswith("STU_")]
pts = []
for o in objs:
    stack = [o]
    while stack:
        x = stack.pop(); stack.extend(x.children)
        if x.type == "MESH":
            pts += [x.matrix_world @ Vector(c) for c in x.bound_box]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
ctr = (lo + hi) / 2; S = max((hi - lo).length, 1e-3)   # subject size in metres
floor_z = lo.z
print(f"SUBJECT size {S:.3f} m centre {tuple(round(v, 3) for v in ctr)} floor z {floor_z:.4f}")

for o in [o for o in bpy.data.objects if o.name.startswith("STU_")]:
    bpy.data.objects.remove(o, do_unlink=True)
col = bpy.data.collections.get("STU") or bpy.data.collections.new("STU")
if col.name not in sc.collection.children:
    sc.collection.children.link(col)


def mat(name, base, rough=0.5, coat=0.0, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = principled(m)
    b.inputs["Base Color"].default_value = (*base, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (1, 1, 1, 1); b.inputs["Emission Strength"].default_value = emit
    return m


def mesh_obj(name, op, **kw):
    op(**kw); o = bpy.context.active_object; o.name = name
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o); return o


fl = mesh_obj("STU_Floor", bpy.ops.mesh.primitive_plane_add, size=S * 30, location=(ctr.x, ctr.y, floor_z))
fl.data.materials.append(mat("STU_MAT_Floor", (0.012, 0.012, 0.014), rough=0.22, coat=0.6))
wall = mesh_obj("STU_Backdrop", bpy.ops.mesh.primitive_cylinder_add, vertices=96, radius=S * 9, depth=S * 7,
                location=(ctr.x, ctr.y, floor_z + S * 3.5))
for p in wall.data.polygons: p.flip()            # faces point inward; the camera must stay INSIDE it
wall.data.materials.append(mat("STU_MAT_Wall", (0.035, 0.037, 0.042), rough=0.8))
w = sc.world or bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.004, 0.004, 0.006, 1); bg.inputs["Strength"].default_value = 1.0

tgt = bpy.data.objects.new("STU_Target", None); col.objects.link(tgt); tgt.location = ctr
k = S * S   # area-light watts scale with distance squared


def light(name, loc, energy, size, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, "AREA"); d.energy = energy * k; d.size = size * S; d.color = color
    o = bpy.data.objects.new(name, d); col.objects.link(o); o.location = ctr + Vector(loc) * S
    t = o.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"


light("STU_Key", (1.4, -1.8, 1.8), 120, 1.2)
light("STU_RimL", (-2.0, 1.0, 1.0), 80, 0.8, (0.7, 0.8, 1.0))
light("STU_RimR", (2.0, 1.3, 0.8), 60, 0.8, (1.0, 0.85, 0.7))
light("STU_Top", (0, 0, 2.4), 70, 2.0)
for nm, loc, rot, sx, sy, st in (("STU_StripL", (-1.9, -0.5, 0.9), (0, 90, 20), 0.15, 1.6, 8),
                                 ("STU_StripR", (1.9, -0.3, 0.9), (0, 90, -20), 0.15, 1.6, 8),
                                 ("STU_StripTop", (0, 0.3, 1.9), (0, 0, 0), 2.4, 0.4, 6)):
    s = mesh_obj(nm, bpy.ops.mesh.primitive_plane_add, size=1, location=ctr + Vector(loc) * S,
                 rotation=tuple(math.radians(r) for r in rot))
    s.scale = (sx * S, sy * S, 1)
    s.data.materials.append(mat(nm + "_MAT", (0, 0, 0), emit=st))
    s.visible_camera = False; s.visible_shadow = False
for l in bpy.data.lights:
    if hasattr(l, "transmission_factor"):
        l.transmission_factor = 0.0

if sc.camera is None:
    cd = bpy.data.cameras.new("STU_Cam"); cd.lens = 85
    cam = bpy.data.objects.new("STU_Cam", cd); col.objects.link(cam); sc.camera = cam
    cam.location = ctr + Vector((0.9, -2.6, 0.6)) * S
    t = cam.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
if (sc.camera.matrix_world.translation - Vector((ctr.x, ctr.y, sc.camera.matrix_world.translation.z))).length > S * 9:
    print("WARN camera is outside the backdrop cylinder: frames will render black")

sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_depth = "16"
if a.engine == "cycles":
    sc.render.engine = "CYCLES"; sc.cycles.samples = 48; sc.cycles.use_denoising = True
    sc.cycles.denoising_use_gpu = True
else:
    sc.render.engine = "BLENDER_EEVEE"; sc.eevee.use_raytracing = True
    sc.eevee.taa_render_samples = max(sc.eevee.taa_render_samples, 32)
print("STUDIO OK lights", len([o for o in col.objects if o.type == "LIGHT"]), "strips 3")
if a.save:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save), copy=True); print("SAVED", a.save)
if a.render:
    sc.render.resolution_percentage = a.percent; sc.render.filepath = os.path.abspath(a.render)
    bpy.ops.render.render(write_still=True); print("RENDERED", sc.render.filepath)
