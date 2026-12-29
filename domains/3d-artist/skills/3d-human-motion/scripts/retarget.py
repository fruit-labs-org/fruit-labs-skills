"""Put recorded motion (BVH or an armature) on a character rig. Headless:

  blender -b character.blend --python retarget.py -- --target Rig --bvh walk.bvh --map map.json --save out.blend
  (or --source OtherArmature instead of --bvh)

map.json: {"root": "<target hips bone>", "bones": {"<target bone>": "<source bone>", ...}}

It copies each source bone's world rotation change from rest onto the target, corrects the
difference in rest bone directions (A-pose against T-pose), scales hip travel by hip height,
and writes one key per frame. Both rigs must face the same way at rest, and the target bones
must use the default "inherit rotation/scale/location" options. It never saves over the input.
"""
import bpy, sys, os, json, argparse
from mathutils import Matrix

ap = argparse.ArgumentParser()
ap.add_argument("--target", required=True)
ap.add_argument("--map", required=True)
ap.add_argument("--bvh"); ap.add_argument("--source")
ap.add_argument("--bvh-scale", type=float, default=1.0, help="0.01 for centimetre files")
ap.add_argument("--start", type=int); ap.add_argument("--end", type=int)
ap.add_argument("--no-align", action="store_true", help="rest poses already match exactly")
ap.add_argument("--save", required=True)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
if bool(a.bvh) == bool(a.source):
    sys.exit("give exactly one of --bvh or --source")
if os.path.exists(a.save) or os.path.abspath(a.save) == bpy.data.filepath:
    sys.exit(f"refusing to overwrite {a.save}")

sc = bpy.context.scene
tgt = bpy.data.objects[a.target]
if a.bvh:
    before = set(bpy.data.objects)
    bpy.ops.import_anim.bvh(filepath=os.path.abspath(a.bvh), global_scale=a.bvh_scale,
                            update_scene_fps=False, rotate_mode="QUATERNION")
    src = (set(bpy.data.objects) - before).pop()
else:
    src = bpy.data.objects[a.source]

cfg = json.load(open(a.map))
bones, root = cfg["bones"], cfg["root"]
missing = [t for t in bones if t not in tgt.data.bones] + [s for s in bones.values() if s not in src.data.bones]
if missing or root not in bones:
    sys.exit(f"map error: missing bones {missing}, root '{root}' must be in 'bones'")

rng = src.animation_data.action.frame_range
start = a.start if a.start is not None else int(rng[0])
end = a.end if a.end is not None else int(rng[1])
S, T = src.matrix_world.copy(), tgt.matrix_world.copy()
Tq = T.to_quaternion()


def rest_world(obj, mw, name):
    b = obj.data.bones[name]
    return mw @ b.head_local, mw @ b.tail_local, (mw @ b.matrix_local).to_quaternion()


fix = {}
for t, s in bones.items():
    th, tt, tq = rest_world(tgt, T, t)
    sh, st, sq = rest_world(src, S, s)
    align = (tt - th).rotation_difference(st - sh)
    if a.no_align or t == root:
        align = align.__class__()
    fix[t] = (sq.inverted(), align @ tq)

t_hip = rest_world(tgt, T, root)[0]
s_hip = rest_world(src, S, bones[root])[0]
if s_hip.z <= 0 or t_hip.z <= 0:
    sys.exit("hips must be above z=0 at rest (stand both rigs on the floor)")
scale = t_hip.z / s_hip.z

order, stack = [], [b for b in tgt.data.bones if b.parent is None]
while stack:
    b = stack.pop(); order.append(b); stack.extend(b.children)

for f in range(start, end + 1):
    sc.frame_set(f)
    posed = {}
    for b in order:
        pb = tgt.pose.bones[b.name]
        base = (posed[b.parent.name] @ b.parent.matrix_local.inverted() @ b.matrix_local
                if b.parent else b.matrix_local.copy())
        basis = Matrix.Identity(4)
        if b.name in bones:
            sp = src.pose.bones[bones[b.name]]
            inv_rest, t_rest = fix[b.name]
            want = Tq.inverted() @ ((S @ sp.matrix).to_quaternion() @ inv_rest @ t_rest)
            rot = base.to_quaternion().inverted() @ want
            basis = rot.to_matrix().to_4x4()
            if b.name == root:
                pos = t_hip + ((S @ sp.matrix).translation - s_hip) * scale
                basis.translation = base.inverted() @ (T.inverted() @ pos)
            pb.rotation_mode = "QUATERNION"
            prev = pb.rotation_quaternion.copy()
            q = basis.to_quaternion()
            if f > start:
                q.make_compatible(prev)
            pb.rotation_quaternion = q
            pb.keyframe_insert("rotation_quaternion", frame=f)
            if b.name == root:
                pb.location = basis.translation
                pb.keyframe_insert("location", frame=f)
        posed[b.name] = base @ basis

if a.bvh:
    bpy.data.objects.remove(src)
sc.frame_start, sc.frame_end = start, end
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save))
print(f"RETARGET OK bones {len(bones)} frames {start}-{end} hip_scale {scale:.3f} -> {a.save}")
