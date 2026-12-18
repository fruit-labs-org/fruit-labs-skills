"""Contact and intersection check for a product resting on a surface. Headless:

  blender -b scene.blend --python check_contact.py -- --subject PRD_root [--frames 1,60,120] [--max-gap-mm 0.5]

For every frame:
- For the subject's lowest vertices (within 2 mm of the lowest point) it casts a ray down from
  --probe-mm above each vertex, skips hits on the subject itself, and measures vertex z minus surface z.
- Positive = gap (floating if the smallest gap > --max-gap-mm, default 0.5 mm).
- Negative = the vertex is under the surface (intersecting if deeper than --max-sink-mm, default 0.05 mm).
  Exact coplanar contact (0.00) is OK. Real work aimed for 0.01-0.05 mm.
Exit code 1 if any frame floats or intersects, so it can gate a farm submit.
--subject is the root object; all its descendants count as the subject.
"""
import bpy, sys, argparse, statistics
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--subject", required=True); ap.add_argument("--frames", default="")
ap.add_argument("--max-gap-mm", type=float, default=0.5)
ap.add_argument("--max-sink-mm", type=float, default=0.05)
ap.add_argument("--probe-mm", type=float, default=10.0, help="rays start this far above each low vertex")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene
root = bpy.data.objects[a.subject]
subj, st = [], [root]
while st:
    o = st.pop(); st.extend(o.children); subj.append(o)
names = {o.name for o in subj}
frames = [int(f) for f in a.frames.split(",")] if a.frames else [sc.frame_current]


def world_bvh(o, dg):
    ev = o.evaluated_get(dg); me = ev.to_mesh()
    mw = o.matrix_world
    bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [p.vertices[:] for p in me.polygons])
    pts = [mw @ v.co for v in me.vertices]
    ev.to_mesh_clear(); return bvh, pts


bad = False
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    pts, sb = [], []
    for o in subj:
        if o.type == "MESH" and not o.hide_render:
            b, p = world_bvh(o, dg); sb.append(b); pts += p
    zmin = min(p.z for p in pts)
    low = [p for p in pts if p.z < zmin + 0.002]
    gaps = []   # + = above the surface (floating), - = below it (sinking in)
    for p in low[::max(1, len(low) // 300)]:
        origin = p + Vector((0, 0, a.probe_mm / 1000))
        for _ in range(8):   # skip hits on the subject itself
            hit, loc, n, i, ob, m = sc.ray_cast(dg, origin, Vector((0, 0, -1)))
            if not hit: break
            if ob.name in names:
                origin = loc - Vector((0, 0, 1e-6)); continue
            gaps.append(((p.z - loc.z) * 1000, ob.name)); break
    if gaps:
        g = sorted(x[0] for x in gaps)
        floating = g[0] > a.max_gap_mm
        sinking = g[0] < -a.max_sink_mm
        print(f"CONTACT frame {f} lowest_pts {len(low)} min_gap_mm {g[0]:.3f} median_gap_mm {statistics.median(g):.3f} "
              f"surface {gaps[0][1]} -> {'FLOATING' if floating else ('INTERSECTS' if sinking else 'OK')}")
        bad |= floating or sinking
    else:
        print(f"CONTACT frame {f}: no surface under the subject (in the air, or no floor)")
sys.exit(1 if bad else 0)
