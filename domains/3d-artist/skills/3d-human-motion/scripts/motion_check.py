"""Number checks on a moving character. Headless, read only:

  blender -b shot.blend --python motion_check.py -- --armature Rig --feet foot.L,foot.R \
      [--meshes Body,Shoe.L --obstacles Chair,Wall] [--floor 0] [--start 1 --end 240]

Checks: foot sliding while planted, feet or meshes under the floor, sudden bone rotation
jumps, and mesh overlap with obstacles. Feet use the lower end of each foot bone, so the
floor test is only exact when --meshes includes the shoes. Exit 1 on any failure.
"""
import bpy, sys, math, argparse
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--armature", required=True); ap.add_argument("--feet", required=True)
ap.add_argument("--meshes", default=""); ap.add_argument("--obstacles", default="")
ap.add_argument("--floor", type=float, default=0.0)
ap.add_argument("--start", type=int); ap.add_argument("--end", type=int)
ap.add_argument("--contact-cm", type=float, default=2.0, help="planted = this close to the foot's lowest height")
ap.add_argument("--slide-cm", type=float, default=0.5, help="allowed travel per frame while planted")
ap.add_argument("--sink-cm", type=float, default=0.5)
ap.add_argument("--jump-deg", type=float, default=35.0, help="allowed bone turn per frame")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
sc = bpy.context.scene
arm = bpy.data.objects[a.armature]
feet = a.feet.split(",")
meshes = [bpy.data.objects[n] for n in a.meshes.split(",") if n]
obstacles = [bpy.data.objects[n] for n in a.obstacles.split(",") if n]
start = a.start if a.start is not None else sc.frame_start
end = a.end if a.end is not None else sc.frame_end


def geom(o, dg):
    ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = ev.matrix_world
    v = [mw @ x.co for x in me.vertices]; p = [f.vertices[:] for f in me.polygons]
    ev.to_mesh_clear()
    return v, p


track, rots = {n: [] for n in feet}, {}
jumps, sunk, hits = [], [], []
for f in range(start, end + 1):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    ev = arm.evaluated_get(dg); mw = ev.matrix_world
    for n in feet:
        pb = ev.pose.bones[n]
        low = min((mw @ pb.head, mw @ pb.tail), key=lambda p: p.z)
        track[n].append((f, low.copy(), (mw @ pb.head).copy()))
    for pb in ev.pose.bones:
        q = (mw @ pb.matrix).to_quaternion()
        if pb.name in rots:
            d = math.degrees(rots[pb.name].rotation_difference(q).angle)
            d = min(d, 360 - d)
            if d > a.jump_deg:
                jumps.append((f, pb.name, round(d)))
        rots[pb.name] = q
    obs = [(o.name, BVHTree.FromPolygons(*geom(o, dg))) for o in obstacles]
    for m in meshes:
        v, p = geom(m, dg)
        depth = (a.floor - min(x.z for x in v)) * 100
        if depth > a.sink_cm:
            sunk.append((f, m.name, round(depth, 1)))
        if obs:
            tree = BVHTree.FromPolygons(v, p)
            hits += [(f, m.name, n) for n, t in obs if tree.overlap(t)]

slides = []
for n, rows in track.items():
    ground = min(r[1].z for r in rows)
    for (_, p0, h0), (f, p1, h1) in zip(rows, rows[1:]):
        if max(p0.z, p1.z) - ground > a.contact_cm / 100:
            continue
        # a rolling foot pivots on one end, so take the end that moved least
        move = min((p1.xy - p0.xy).length, (h1.xy - h0.xy).length) * 100
        if move > a.slide_cm:
            slides.append((f, n, round(move, 2)))
    for f, p, _ in rows:
        if (a.floor - p.z) * 100 > a.sink_cm:
            sunk.append((f, n, round((a.floor - p.z) * 100, 1)))

bad = False
for label, items in (("foot_slide_cm", slides), ("under_floor_cm", sunk), ("pose_jump_deg", jumps), ("overlap", hits)):
    print(f"MOTION {label}: {len(items)} {'FAIL ' + str(items[:5]) if items else 'OK'}")
    bad |= bool(items)
if not meshes:
    print("MOTION note: no --meshes, so shoe soles and overlaps were not checked")
sys.exit(1 if bad else 0)
