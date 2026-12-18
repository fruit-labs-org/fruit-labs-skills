"""Example product-studio scene: 12 procedural models + 3D text, 10 s @ 30 fps, 1280x720 EEVEE.

Smoke test and template for the blender-3d-film skill. Headless only:
  blender -b --factory-startup --python example_scene.py -- /abs/out.blend
  blender -b --factory-startup --python example_scene.py -- /abs/out.blend --render /abs/f150.png --frame 150 --percent 25
Options:
  --fonts DIR    folder with Title.ttf / Body.ttf (optional; Blender's built-in font is used otherwise)
  --render PNG   also render one still after saving   --frame N (default 150)   --percent P (default 100)
Prints BUILT <path> and RENDERED <path>; exits non-zero on failure.
"""
import bpy, bmesh, math, sys, os, argparse
from mathutils import Vector

_ap = argparse.ArgumentParser()
_ap.add_argument("out")
_ap.add_argument("--fonts", default="")
_ap.add_argument("--render", default="")
_ap.add_argument("--frame", type=int, default=150)
_ap.add_argument("--percent", type=int, default=100)
ARGS = _ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
OUT = os.path.abspath(ARGS.out)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.name = "Scene"
col = sc.collection

def mat(name, base, metal=0.0, rough=0.4, trans=0.0, emit=None, ior=1.45, coat=0.0, noise=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1)
        b.inputs["Emission Strength"].default_value = emit[1]
    if trans > 0:
        m.use_raytrace_refraction = True; m.surface_render_method = "DITHERED"
    if noise:  # fine procedural texture for detail testing (wood / brushed)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = noise[0]
        w.inputs["Distortion"].default_value = noise[1]
        nt.links.new(tc.outputs["Object"], w.inputs["Vector"])
        cr = nt.nodes.new("ShaderNodeValToRGB")
        cr.color_ramp.elements[0].color = (*[c * 0.55 for c in base], 1)
        cr.color_ramp.elements[1].color = (*base, 1)
        nt.links.new(w.outputs["Fac"], cr.inputs["Fac"])
        nt.links.new(cr.outputs["Color"], b.inputs["Base Color"])
    return m

def finish(o, m, sub=0, bevel=0.0, smooth=True):
    o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = 3
    if sub:
        s = o.modifiers.new("sub", "SUBSURF"); s.levels = sub; s.render_levels = sub
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o

def add(op, **kw):
    op(**kw); return bpy.context.active_object

# ---------- studio ----------
floor = add(bpy.ops.mesh.primitive_plane_add, size=40)
finish(floor, mat("Floor", (0.012, 0.012, 0.014), rough=0.22, coat=0.6), smooth=False)
wall = add(bpy.ops.mesh.primitive_cylinder_add, vertices=96, radius=13, depth=10, location=(0, 0, 5))
for p in wall.data.polygons: p.flip()
finish(wall, mat("Wall", (0.035, 0.037, 0.042), rough=0.8))
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.004, 0.006, 1)

def light(name, kind, loc, energy, size, color=(1, 1, 1), rot=None):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    if kind == "AREA": d.size = size
    o = bpy.data.objects.new(name, d); col.objects.link(o); o.location = loc
    tr = o.constraints.new("TRACK_TO"); tr.target = target; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
    return o

target = bpy.data.objects.new("Target", None); col.objects.link(target); target.location = (0, 0, 0.35)

# ---------- turntable ----------
table = add(bpy.ops.mesh.primitive_cylinder_add, vertices=128, radius=2.9, depth=0.12, location=(0, 0, 0.06))
finish(table, mat("Table", (0.05, 0.05, 0.055), metal=0.9, rough=0.28, noise=(60, 0.5)), bevel=0.02)
pivot = bpy.data.objects.new("Pivot", None); col.objects.link(pivot)
table.parent = pivot

models = []
def place(o, i, n, z=0.12):
    a = 2 * math.pi * i / n
    o.location = (2.25 * math.cos(a), 2.25 * math.sin(a), z + o.location.z)
    o.parent = pivot
    o.keyframe_insert("rotation_euler", frame=1)
    o.rotation_euler.z += math.radians(120 if i % 2 else -120)
    o.keyframe_insert("rotation_euler", frame=300)
    models.append(o.name)

N = 12
# 1 smartwatch: case + screen + strap
w = add(bpy.ops.mesh.primitive_cube_add, size=1, location=(0, 0, 0.26)); w.name = "M01_Watch"
w.scale = (0.38, 0.06, 0.44); bpy.ops.object.transform_apply(scale=True)
finish(w, mat("Steel", (0.6, 0.6, 0.62), metal=1, rough=0.18), sub=2, bevel=0.05)
scr = add(bpy.ops.mesh.primitive_plane_add, size=1, location=(0, -0.031, 0.26), rotation=(math.radians(90), 0, 0))
scr.scale = (0.3, 0.36, 1); scr.parent = w; scr.location = (0, -0.031, 0)
finish(scr, mat("Screen", (0.0, 0.0, 0.0), rough=0.05, emit=((0.15, 0.55, 1.0), 2.5)), smooth=False)
st = add(bpy.ops.mesh.primitive_torus_add, major_radius=0.33, minor_radius=0.05, location=(0, 0.04, 0.26))
st.scale = (0.62, 1, 1.35); st.parent = w; st.location = (0, 0.05, 0)
finish(st, mat("Strap", (0.02, 0.02, 0.02), rough=0.65))
place(w, 0, N)
# 2 earbud case (capsule)
e = add(bpy.ops.mesh.primitive_uv_sphere_add, segments=64, ring_count=32, location=(0, 0, 0.2)); e.name = "M02_BudsCase"
e.scale = (0.38, 0.2, 0.22); finish(e, mat("WhitePlastic", (0.85, 0.85, 0.86), rough=0.3, coat=0.5))
place(e, 1, N)
# 3 glass vase via screw profile
bm = bmesh.new(); prof = [(0.06, 0), (0.22, 0.08), (0.26, 0.25), (0.14, 0.5), (0.1, 0.68), (0.14, 0.75)]
vs = [bm.verts.new((x, 0, z)) for x, z in prof]
for a, b in zip(vs, vs[1:]): bm.edges.new((a, b))
me = bpy.data.meshes.new("vase"); bm.to_mesh(me); v = bpy.data.objects.new("M03_GlassVase", me); col.objects.link(v)
sw = v.modifiers.new("screw", "SCREW"); sw.steps = 64; sw.render_steps = 64
so = v.modifiers.new("solid", "SOLIDIFY"); so.thickness = 0.012
finish(v, mat("Glass", (0.9, 0.97, 1.0), rough=0.02, trans=1.0, ior=1.5), sub=1)
place(v, 2, N)
# 4 gold monkey bust
mk = add(bpy.ops.mesh.primitive_monkey_add, size=0.5, location=(0, 0, 0.3)); mk.name = "M04_GoldBust"
finish(mk, mat("Gold", (1.0, 0.72, 0.32), metal=1, rough=0.15), sub=2)
place(mk, 3, N)
# 5 gear
bm = bmesh.new(); T = 18
pts = []
for k in range(T * 4):
    a = 2 * math.pi * k / (T * 4); r = 0.34 if (k % 4) in (1, 2) else 0.27
    pts.append(bm.verts.new((r * math.cos(a), r * math.sin(a), 0)))
f = bm.faces.new(pts); ext = bmesh.ops.extrude_face_region(bm, geom=[f])
bmesh.ops.translate(bm, vec=(0, 0, 0.09), verts=[x for x in ext["geom"] if isinstance(x, bmesh.types.BMVert)])
me = bpy.data.meshes.new("gear"); bm.to_mesh(me); g = bpy.data.objects.new("M05_Gear", me); col.objects.link(g)
g.rotation_euler = (math.radians(90), 0, 0); g.location.z = 0.36
finish(g, mat("Brass", (0.8, 0.55, 0.25), metal=1, rough=0.3, noise=(80, 1.0)), bevel=0.008, smooth=False)
place(g, 4, N)
# 6 ceramic mug
mg = add(bpy.ops.mesh.primitive_cylinder_add, vertices=64, radius=0.2, depth=0.4, location=(0, 0, 0.2)); mg.name = "M06_Mug"
sm = mg.modifiers.new("solid", "SOLIDIFY"); sm.thickness = 0.02
bpy.ops.object.mode_set(mode="EDIT"); bm = bmesh.from_edit_mesh(mg.data)
top = [f for f in bm.faces if f.normal.z > 0.9]; bmesh.ops.delete(bm, geom=top, context="FACES")
bmesh.update_edit_mesh(mg.data); bpy.ops.object.mode_set(mode="OBJECT")
finish(mg, mat("Ceramic", (0.75, 0.2, 0.12), rough=0.25, coat=1.0), sub=1)
hd = add(bpy.ops.mesh.primitive_torus_add, major_radius=0.11, minor_radius=0.025, location=(0.22, 0, 0.2), rotation=(math.radians(90), 0, 0))
hd.parent = mg; hd.location = (0.22, 0, 0); hd.data.materials.append(mg.data.materials[0])
place(mg, 5, N)
# 7 chrome sphere
cs = add(bpy.ops.mesh.primitive_uv_sphere_add, segments=96, ring_count=48, radius=0.27, location=(0, 0, 0.27)); cs.name = "M07_ChromeSphere"
finish(cs, mat("Chrome", (0.95, 0.95, 0.95), metal=1, rough=0.03))
place(cs, 6, N)
# 8 bottle via screw
bm = bmesh.new(); prof = [(0.0, 0), (0.16, 0), (0.17, 0.05), (0.17, 0.42), (0.07, 0.55), (0.05, 0.7), (0.055, 0.72)]
vs = [bm.verts.new((x, 0, z)) for x, z in prof]
for a, b in zip(vs, vs[1:]): bm.edges.new((a, b))
me = bpy.data.meshes.new("bottle"); bm.to_mesh(me); bt = bpy.data.objects.new("M08_Bottle", me); col.objects.link(bt)
s2 = bt.modifiers.new("screw", "SCREW"); s2.steps = 64; s2.render_steps = 64
finish(bt, mat("GreenGlass", (0.2, 0.6, 0.3), rough=0.05, trans=1.0, ior=1.5), sub=1)
place(bt, 7, N)
# 9 rubber dice
d = add(bpy.ops.mesh.primitive_cube_add, size=0.36, location=(0, 0, 0.18)); d.name = "M09_Dice"
finish(d, mat("Rubber", (0.9, 0.15, 0.2), rough=0.55), bevel=0.05, smooth=True)
for k, (x, z) in enumerate([(-0.09, 0.09), (0, 0), (0.09, -0.09)]):
    dot = add(bpy.ops.mesh.primitive_uv_sphere_add, radius=0.03, location=(0, 0, 0)); dot.parent = d
    dot.location = (x, -0.18, z); dot.scale.y = 0.3
    finish(dot, mat("Pip%d" % k, (0.95, 0.95, 0.95), rough=0.3))
place(d, 8, N)
# 10 coin stack
for k in range(7):
    c = add(bpy.ops.mesh.primitive_cylinder_add, vertices=64, radius=0.16, depth=0.035, location=(0.02 * math.sin(k), 0.02 * math.cos(k * 1.7), 0.02 + k * 0.037))
    if k == 0:
        base = c; c.name = "M10_Coins"; finish(c, mat("Silver", (0.85, 0.86, 0.9), metal=1, rough=0.22, noise=(120, 0.2)), bevel=0.006)
    else:
        c.parent = base; c.location = (0.02 * math.sin(k), 0.02 * math.cos(k * 1.7), k * 0.037)
        finish(c, base.data.materials[0], bevel=0.006)
place(base, 9, N)
# 11 crystal gem
cr = add(bpy.ops.mesh.primitive_ico_sphere_add, subdivisions=1, radius=0.26, location=(0, 0, 0.3)); cr.name = "M11_Crystal"
cr.scale.z = 1.4; finish(cr, mat("Amethyst", (0.6, 0.3, 0.9), rough=0.0, trans=1.0, ior=1.6), smooth=False)
place(cr, 10, N)
# 12 wooden ring
wd = add(bpy.ops.mesh.primitive_torus_add, major_radius=0.24, minor_radius=0.08, location=(0, 0, 0.32), rotation=(math.radians(90), 0, 0)); wd.name = "M12_WoodRing"
finish(wd, mat("Wood", (0.55, 0.32, 0.15), rough=0.5, noise=(14, 6.0)))
place(wd, 11, N)

pivot.keyframe_insert("rotation_euler", frame=1)
pivot.rotation_euler.z = math.radians(75)
pivot.keyframe_insert("rotation_euler", frame=300)

# ---------- text ----------
def text(body, font, size, loc, extrude, m, align="CENTER"):
    cu = bpy.data.curves.new(body, "FONT"); cu.body = body; cu.size = size; cu.extrude = extrude
    cu.bevel_depth = extrude * 0.25; cu.align_x = align; cu.align_y = "CENTER"
    fp = os.path.join(ARGS.fonts, font) if ARGS.fonts else ""
    if fp and os.path.exists(fp):
        cu.font = bpy.data.fonts.load(fp, check_existing=True)   # else Blender's built-in font
    o = bpy.data.objects.new(body, cu); col.objects.link(o); o.location = loc
    o.rotation_euler = (math.radians(90), 0, 0); o.data.materials.append(m)
    return o
tmat = mat("TitleSteel", (0.9, 0.9, 0.92), metal=1, rough=0.12)
title = text("STUDIO TEST", "Title.ttf", 0.62, (0, 2.6, 2.1), 0.05, tmat)
sub = text("RENDERED AT 720P  /  UPSCALED TO 4K", "Body.ttf", 0.13, (0, 2.6, 1.55), 0.0,
           mat("SubGlow", (0, 0, 0), emit=((0.85, 0.9, 1.0), 3.0)))
fine = text("12 MODELS  .  EEVEE  .  TWO-MACHINE FARM  .  REAL-ESRGAN", "Body.ttf", 0.055, (0, 2.6, 1.32), 0.0,
            mat("FineGlow", (0, 0, 0), emit=((0.6, 0.65, 0.75), 2.0)))
for o, f0 in ((title, 40), (sub, 70), (fine, 90)):  # rise + fade-in via scale
    o.scale = (0.001, 0.001, 0.001); o.keyframe_insert("scale", frame=f0)
    o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f0 + 24)

# ---------- softbox strips (give glass/chrome something to reflect) ----------
for nm, loc, rot, sx, sy, st in (("StripL", (-5.5, -1.5, 2.6), (0, math.radians(90), math.radians(20)), 0.5, 4.5, 9),
                                  ("StripR", (5.5, -1.0, 2.6), (0, math.radians(90), math.radians(-20)), 0.5, 4.5, 9),
                                  ("StripTop", (0, 1.0, 5.5), (0, 0, 0), 7.0, 1.2, 6),
                                  ("StripBack", (0, 8.5, 0.6), (math.radians(90), 0, 0), 9.0, 0.25, 8)):
    sp = add(bpy.ops.mesh.primitive_plane_add, size=1, location=loc, rotation=rot); sp.name = nm; sp.scale = (sx, sy, 1)
    finish(sp, mat(nm + "M", (0, 0, 0), emit=((1, 1, 1), st)), smooth=False)
    sp.visible_shadow = False; sp.visible_camera = False

# ---------- lights ----------
light("Key", "AREA", (4, -5, 5), 900, 4)
light("RimL", "AREA", (-6, 3, 3), 600, 3, (0.7, 0.8, 1.0))
light("RimR", "AREA", (6, 4, 2.5), 450, 3, (1.0, 0.85, 0.7))
light("Top", "AREA", (0, 0, 7), 500, 6)

# ---------- camera: wide establishing -> push in -> settle on title ----------
cd = bpy.data.cameras.new("Cam"); cd.lens = 35; cd.dof.use_dof = True; cd.dof.focus_object = target; cd.dof.aperture_fstop = 4.0
cam = bpy.data.objects.new("Cam", cd); col.objects.link(cam); sc.camera = cam
tr = cam.constraints.new("TRACK_TO"); tr.target = target; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
for f, loc, tz in ((1, (5.0, -7.6, 3.4), 0.3), (150, (2.2, -5.6, 1.6), 0.45), (300, (0, -7.2, 2.2), 1.3)):
    cam.location = loc; cam.keyframe_insert("location", frame=f)
    target.location.z = tz; target.keyframe_insert("location", frame=f)

# ---------- render settings ----------
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 64
sc.eevee.use_raytracing = True
sc.render.use_motion_blur = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, 100
sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 300
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_depth = "16"
try:
    bpy.ops.file.pack_all()   # packs fonts too, so a farm worker needs nothing installed
except RuntimeError as e:
    print("PACK WARN", e)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("BUILT", OUT, "models", len(models), models)

if ARGS.render:
    sc.frame_set(ARGS.frame)
    sc.render.resolution_percentage = ARGS.percent
    sc.render.filepath = os.path.abspath(ARGS.render)
    bpy.ops.render.render(write_still=True)
    if not os.path.exists(sc.render.filepath):
        print("RENDER FAILED", sc.render.filepath); sys.exit(1)
    print("RENDERED", sc.render.filepath)
