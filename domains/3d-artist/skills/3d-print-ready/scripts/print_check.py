"""Printability check + STL/3MF export for one object. Headless:

  blender -b model.blend --python print_check.py -- --object PART [--min-wall-mm 1.2] [--overhang-deg 45]
         [--stl /abs/part.stl] [--3mf /abs/part.3mf] [--scale-to-mm]

Checks (on the evaluated mesh, modifiers applied, world scale applied):
- DIMS in mm (scene unit scale applied) and VOLUME in cm3 (needs a closed mesh).
- WATERTIGHT: non-manifold edges, boundary (open) edges, loose verts/edges, zero-area faces.
- NORMALS: inside-out shells (signed volume < 0).
- SELF-INTERSECTION: triangle pairs overlapping within the same mesh (BVH).
- THIN WALLS: from sampled faces, a ray goes inward (-normal); hit distance < --min-wall-mm is reported.
- OVERHANG: area of downward faces steeper than --overhang-deg from vertical (needs supports on FDM/resin),
  ignoring faces on the bed (lowest 0.2 mm).
Exports:
- STL via bpy.ops.wm.stl_export (binary, mm if --scale-to-mm and the scene is in metres).
- 3MF: Blender has no built-in 3MF exporter, so this writes a minimal core-spec 3MF (zip + 3D/3dmodel.model,
  unit="millimeter"). Slicers read it; material/colour/print settings are not included.
Exit 1 if not watertight, inside-out or self-intersecting. Thin walls and overhangs are warnings.
"""
import bpy, bmesh, sys, os, math, argparse, random, zipfile
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--object", required=True); ap.add_argument("--min-wall-mm", type=float, default=1.2)
ap.add_argument("--overhang-deg", type=float, default=45); ap.add_argument("--stl", default="")
ap.add_argument("--3mf", dest="tmf", default=""); ap.add_argument("--scale-to-mm", action="store_true")
ap.add_argument("--samples", type=int, default=2000)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene
ob = bpy.data.objects[a.object]
unit_mm = sc.unit_settings.scale_length * 1000.0        # 1 BU in mm (metric scene, scale 1 -> 1000)
dg = bpy.context.evaluated_depsgraph_get()
me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
bm = bmesh.new(); bm.from_mesh(me)
bmesh.ops.triangulate(bm, faces=bm.faces)
bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table()

lo = Vector((min(v.co.x for v in bm.verts), min(v.co.y for v in bm.verts), min(v.co.z for v in bm.verts)))
hi = Vector((max(v.co.x for v in bm.verts), max(v.co.y for v in bm.verts), max(v.co.z for v in bm.verts)))
dims = (hi - lo) * unit_mm
print(f"DIMS {dims.x:.2f} x {dims.y:.2f} x {dims.z:.2f} mm  tris {len(bm.faces)}")

nonman = [e for e in bm.edges if not e.is_manifold]
boundary = [e for e in bm.edges if e.is_boundary]
loose_v = [v for v in bm.verts if not v.link_edges]
loose_e = [e for e in bm.edges if not e.link_faces]
degenerate = [f for f in bm.faces if f.calc_area() * unit_mm ** 2 < 1e-6]
watertight = not (nonman or boundary or loose_v or loose_e)
vol = bm.calc_volume(signed=True) * (unit_mm / 10) ** 3      # cm3
print(f"WATERTIGHT {'yes' if watertight else 'NO'}  non_manifold_edges {len(nonman)} open_edges {len(boundary)} "
      f"loose_verts {len(loose_v)} loose_edges {len(loose_e)} zero_area_faces {len(degenerate)}")
print(f"VOLUME {abs(vol):.2f} cm3  {'(INSIDE-OUT normals: recalculate outside)' if vol < 0 else ''}")

tree = BVHTree.FromBMesh(bm)
pairs = tree.overlap(tree)
selfx = [(i, j) for i, j in pairs if i < j and not set(bm.faces[i].verts) & set(bm.faces[j].verts)]
print(f"SELF_INTERSECTIONS {len(selfx)} triangle pairs")

random.seed(1); thin = []
faces = list(bm.faces); step = max(1, len(faces) // a.samples)
for f in faces[::step]:
    c = f.calc_center_median(); n = f.normal
    if n.length < 0.5: continue
    hit = tree.ray_cast(c - n * 1e-6, -n)
    if hit[0] is not None:
        d = hit[3] * unit_mm
        if d < a.min_wall_mm: thin.append(d)
print(f"THIN_WALLS {len(thin)} of {len(faces[::step])} samples under {a.min_wall_mm} mm"
      + (f" (thinnest {min(thin):.2f} mm)" if thin else ""))

lim = math.cos(math.radians(90 - a.overhang_deg))   # face normal z below -lim = overhang
bed = lo.z + 0.2 / unit_mm
ov = sum(f.calc_area() for f in bm.faces if f.normal.z < -lim and f.calc_center_median().z > bed) * unit_mm ** 2
print(f"OVERHANG {ov:.1f} mm2 steeper than {a.overhang_deg} deg from vertical (supports or reorient)")
if lo.z * unit_mm > 0.01 or lo.z * unit_mm < -0.01:
    print(f"NOTE lowest point z = {lo.z * unit_mm:.2f} mm; slicers drop to the bed, but check the orientation")

scale = unit_mm if a.scale_to_mm else 1.0
if a.stl:
    for o in bpy.context.view_layer.objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.wm.stl_export(filepath=os.path.abspath(a.stl), export_selected_objects=True, ascii_format=False,
                          apply_modifiers=True, global_scale=scale, use_scene_unit=False)
    print("STL", a.stl, os.path.getsize(a.stl), "bytes")
if a.tmf:
    vs = "".join(f'<vertex x="{v.co.x * unit_mm:.5f}" y="{v.co.y * unit_mm:.5f}" z="{v.co.z * unit_mm:.5f}"/>' for v in bm.verts)
    ts = "".join(f'<triangle v1="{f.verts[0].index}" v2="{f.verts[1].index}" v3="{f.verts[2].index}"/>' for f in bm.faces)
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<resources><object id="1" type="model" name="{ob.name}"><mesh><vertices>{vs}</vertices>'
             f'<triangles>{ts}</triangles></mesh></object></resources><build><item objectid="1"/></build></model>')
    ctypes = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(a.tmf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ctypes); z.writestr("_rels/.rels", rels); z.writestr("3D/3dmodel.model", model)
    print("3MF", a.tmf, os.path.getsize(a.tmf), "bytes")
bm.free(); bpy.data.meshes.remove(me)
ok = watertight and vol >= 0 and not selfx
print("PRINT_CHECK", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
