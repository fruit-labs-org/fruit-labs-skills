"""Export a web/AR-ready GLB (and optional USDZ for AR Quick Look) from a .blend, then audit it. Headless:

  blender -b product.blend --python export_glb.py -- --out /abs/product.glb [--usdz /abs/product.usdz]
         [--collection NAME] [--draco 6] [--max-tex 2048] [--budget-tris 100000] [--budget-mb 10]

- Exports visible mesh objects (or one collection) with modifiers applied, +Y up, metres, PBR materials.
- --draco N: Draco mesh compression level 0-10 (0 = off). Good for big meshes; costs decode time on the client.
  For production, prefer a post-pass with glTF-Transform (meshopt + KTX2/WebP), see the skill.
- --max-tex: downsizes images larger than this before export (the .blend on disk is not changed).
- Audit lines compare against Google Scene Viewer guidance (<=100k triangles, <=10 materials,
  textures <=2048 px, ~10 MB file) and flag non-PBR shader nodes that glTF cannot carry.
- USDZ via Blender's USD exporter (bpy.ops.wm.usd_export with a .usdz path). Check it in AR Quick Look on a device.
Exit 1 if the GLB was not written.
"""
import bpy, os, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True); ap.add_argument("--usdz", default="")
ap.add_argument("--collection", default=""); ap.add_argument("--draco", type=int, default=0)
ap.add_argument("--max-tex", type=int, default=2048); ap.add_argument("--budget-tris", type=int, default=100000)
ap.add_argument("--budget-mb", type=float, default=10.0)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene; vl = bpy.context.view_layer

if a.collection:
    objs = [o for o in bpy.data.collections[a.collection].all_objects if o.type == "MESH"]
else:
    objs = [o for o in sc.objects if o.type == "MESH" and o.visible_get() and not o.hide_render]
for o in vl.objects: o.select_set(False)
for o in objs: o.select_set(True)
if objs: vl.objects.active = objs[0]

dg = bpy.context.evaluated_depsgraph_get()
tris = sum(sum(len(p.vertices) - 2 for p in o.evaluated_get(dg).data.polygons) for o in objs)
mats = {s.material for o in objs for s in o.material_slots if s.material}
ok_nodes = {"BSDF_PRINCIPLED", "OUTPUT_MATERIAL", "TEX_IMAGE", "NORMAL_MAP", "MAPPING", "TEX_COORD", "UVMAP",
            "SEPARATE_COLOR", "MIX", "MIX_RGB", "EMISSION", "VERTEX_COLOR", "ATTRIBUTE", "BSDF_TRANSPARENT", "MATH", "CURVE_RGB", "GROUP_OUTPUT", "FRAME", "REROUTE"}
for m in mats:
    if m.use_nodes:
        odd = sorted({n.type for n in m.node_tree.nodes} - ok_nodes)
        if odd:
            print(f"AUDIT material '{m.name}' uses {odd}: procedural nodes are dropped by glTF; bake them to textures")
big = []
for im in {n.image for m in mats if m.use_nodes for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image}:
    w, h = im.size
    if max(w, h) > a.max_tex:
        f = a.max_tex / max(w, h); im.scale(max(1, int(w * f)), max(1, int(h * f))); big.append(f"{im.name} {w}x{h}")
if big:
    print("RESIZED for export:", big)

os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
kw = dict(filepath=os.path.abspath(a.out), export_format="GLB", use_selection=True, export_apply=True,
          export_yup=True, export_texcoords=True, export_normals=True, export_materials="EXPORT",
          export_animations=True)
if a.draco:
    kw.update(export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=a.draco)
bpy.ops.export_scene.gltf(**kw)
if not os.path.exists(a.out):
    print("GLB NOT WRITTEN"); sys.exit(1)
mb = os.path.getsize(a.out) / 1e6
print(f"GLB {a.out} {mb:.2f} MB  objects {len(objs)} triangles {tris} materials {len(mats)}")
print(f"BUDGET triangles {'OK' if tris <= a.budget_tris else 'OVER'} ({tris}/{a.budget_tris})  "
      f"materials {'OK' if len(mats) <= 10 else 'OVER'} ({len(mats)}/10)  size {'OK' if mb <= a.budget_mb else 'OVER'} ({mb:.2f}/{a.budget_mb} MB)")

if a.usdz:
    bpy.ops.wm.usd_export(filepath=os.path.abspath(a.usdz), selected_objects_only=True, export_materials=True)
    print(f"USDZ {a.usdz} {os.path.getsize(a.usdz) / 1e6:.2f} MB" if os.path.exists(a.usdz) else "USDZ NOT WRITTEN")
