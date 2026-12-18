"""Mantaflow FLIP splash: a water mass thrown at a product, baked and ready to render. Headless only:

  blender -b scene.blend --python flip_splash.py -- --subject PRD_root --cache /abs/cache_dir \
      --start 1 --hit 12 --end 60 [--res 64] [--time-scale 0.2] [--speed 1.7] [--bake] \
      [--save /abs/out.blend] [--render-frames 20,40 --render-dir /abs/dir --percent 25]

Method (from a real watch film; res 160 baked in about 8 min on a laptop for 150 frames):
- Collider: one joined, decimated (<=150k faces) copy of the subject as a COLLISION effector, hidden in render.
  Keep the real product for render; never make the hero mesh itself the effector.
- Domain: tight box around the subject AND the slug (a flow object outside the domain emits nothing), all borders OPEN (a closed floor gave a noisy thin film);
  its bottom sits 2 mm under the floor so water merges into a wet floor material.
- Flow: an elongated sphere (the "slug") with initial velocity, placed so it hits the subject at --hit.
- --time-scale 0.2 = 5x slow motion. Mesh on, mesh_scale 2, smoothing 2/2, speed vectors on (motion blur).
- Water material: transmission 1, IOR 1.333, roughness 0.02, raytrace refraction, thickness mode SLAB
  (SPHERE made the FLIP mesh render as opaque grey).
- Test at --res 48-64 first; hero res 160-200. Cache goes in --cache (use a path on the farm share for farm renders,
  and set it relative to the farm copy after packing).
"""
import bpy, bmesh, sys, os, time, argparse
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("--subject", required=True); ap.add_argument("--cache", required=True)
ap.add_argument("--start", type=int, default=1); ap.add_argument("--hit", type=int, default=12)
ap.add_argument("--end", type=int, default=60); ap.add_argument("--res", type=int, default=64)
ap.add_argument("--time-scale", type=float, default=0.2); ap.add_argument("--speed", type=float, default=1.7)
ap.add_argument("--bake", action="store_true"); ap.add_argument("--save", default="")
ap.add_argument("--render-frames", default=""); ap.add_argument("--render-dir", default="")
ap.add_argument("--percent", type=int, default=25)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene; col = sc.collection; fps = sc.render.fps / sc.render.fps_base
root = bpy.data.objects[a.subject]
subj, st = [], [root]
while st:
    o = st.pop(); st.extend(o.children); subj.append(o)

# ---- collider ----
dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
for o in subj:
    if o.type == "MESH" and not o.hide_render:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
        bm.from_mesh(me); bpy.data.meshes.remove(me)
lo = Vector((min(v.co.x for v in bm.verts), min(v.co.y for v in bm.verts), min(v.co.z for v in bm.verts)))
hi = Vector((max(v.co.x for v in bm.verts), max(v.co.y for v in bm.verts), max(v.co.z for v in bm.verts)))
cme = bpy.data.meshes.new("SIM_ColliderMesh"); bm.to_mesh(cme); bm.free()
coll = bpy.data.objects.new("SIM_Collider", cme); col.objects.link(coll)
if len(cme.polygons) > 150000:
    coll.modifiers.new("Dec", "DECIMATE").ratio = 150000 / len(cme.polygons)
coll.hide_render = True; coll.display_type = "WIRE"
fe = coll.modifiers.new("Fluid", "FLUID"); fe.fluid_type = "EFFECTOR"
fe.effector_settings.effector_type = "COLLISION"; fe.effector_settings.use_effector = True

# ---- flow start point first, so the domain can enclose it ----
size = hi - lo; ctr = (lo + hi) / 2; pad = max(size) * 0.6
d = Vector((0.33, 1.0, -0.30)).normalized()
r = max(size) * 0.12; rl = r * 1.7
travel = a.speed * a.time_scale / fps * (a.hit - a.start)      # sim metres covered before the hit
p0 = ctr - d * (travel + rl + max(size) * 0.5)

# ---- domain: subject + pad, grown to contain the slug (flow outside the domain emits nothing) ----
dlo = Vector((min(lo.x - pad, p0.x - rl * 1.5), min(lo.y - pad, p0.y - rl * 1.5), lo.z - 0.002))
dhi = Vector((max(hi.x + pad, p0.x + rl * 1.5), max(hi.y + pad, p0.y + rl * 1.5), max(hi.z + pad, p0.z + rl * 1.5)))
bpy.ops.mesh.primitive_cube_add(size=1.0); dom = bpy.context.active_object; dom.name = "SIM_FluidDomain"
dom.location = (dlo + dhi) / 2; dom.scale = dhi - dlo
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
md = dom.modifiers.new("Fluid", "FLUID"); md.fluid_type = "DOMAIN"; ds = md.domain_settings
ds.domain_type = "LIQUID"; ds.resolution_max = a.res; ds.time_scale = a.time_scale
ds.use_mesh = True; ds.mesh_scale = 2; ds.mesh_smoothen_pos = 2; ds.mesh_smoothen_neg = 2
ds.use_speed_vectors = True; ds.cache_type = "ALL"; ds.cache_directory = a.cache
ds.cache_frame_end = a.end; ds.cache_frame_start = a.start      # set end first: start is clamped to end
for side in ("bottom", "top", "front", "back", "left", "right"):
    setattr(ds, f"use_collision_border_{side}", False)
for p in dom.data.polygons: p.use_smooth = True
wm = bpy.data.materials.new("SIM_MAT_Water"); wm.use_nodes = True
b = wm.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.9, 0.95, 1.0, 1); b.inputs["Roughness"].default_value = 0.02
b.inputs["Transmission Weight"].default_value = 1.0; b.inputs["IOR"].default_value = 1.333
wm.use_raytrace_refraction = True; wm.surface_render_method = "DITHERED"
try: wm.thickness_mode = "SLAB"
except Exception as e: print("WARN thickness_mode", e)
dom.data.materials.append(wm)

# ---- flow: slug thrown from upper-front-left so it reaches the subject centre at --hit ----
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.0); slug = bpy.context.active_object
slug.name = "SIM_WaterMass"; slug.location = p0
slug.rotation_mode = "QUATERNION"; slug.rotation_quaternion = Vector((0, 1, 0)).rotation_difference(d)
slug.scale = (r, rl, r); slug.hide_render = True; slug.display_type = "WIRE"
mf = slug.modifiers.new("Fluid", "FLUID"); mf.fluid_type = "FLOW"; fs = mf.flow_settings
fs.flow_type = "LIQUID"; fs.flow_behavior = "GEOMETRY"; fs.flow_source = "MESH"
fs.use_initial_velocity = True; fs.velocity_coord = tuple(d * a.speed)
print(f"FLIP res {a.res} time_scale {a.time_scale} sim {a.start}-{a.end} hit {a.hit} cache {a.cache}")

if a.bake:
    os.makedirs(a.cache, exist_ok=True)
    bpy.context.view_layer.objects.active = dom; t = time.time()
    with bpy.context.temp_override(object=dom, active_object=dom):
        r_ = bpy.ops.fluid.bake_all()
    files = sum(len(fs_) for _, _, fs_ in os.walk(a.cache))
    print(f"BAKE {r_} {(time.time() - t) / 60:.1f} min, {files} cache files")
    if not files:
        print("BAKE produced no files"); sys.exit(1)
sc.frame_start, sc.frame_end = a.start, a.end
if a.save:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save)); print("SAVED", a.save)
if a.render_frames and a.render_dir:
    os.makedirs(a.render_dir, exist_ok=True); sc.render.resolution_percentage = a.percent
    for f in [int(x) for x in a.render_frames.split(",")]:
        sc.frame_set(f)
        ev = dom.evaluated_get(bpy.context.evaluated_depsgraph_get())
        print(f"FRAME {f} water verts {len(ev.data.vertices)}")
        sc.render.filepath = os.path.join(a.render_dir, f"flip_f{f:04d}.png")
        bpy.ops.render.render(write_still=True); print("RENDERED", sc.render.filepath)
