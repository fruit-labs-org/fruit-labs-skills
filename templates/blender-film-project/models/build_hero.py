"""Build models/hero.blend: collection PRD_hero with root empty PRD_hero_root (bottom centre at the origin).
  blender -b --factory-startup --python models/build_hero.py
Placeholder: a bevelled rounded block at real size. Replace with the real model (see the 3d-product-model skill)."""
import bpy, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "lib"))
import mats as M
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; col = bpy.data.collections.new("PRD_hero"); sc.collection.children.link(col)
root = bpy.data.objects.new("PRD_hero_root", None); col.objects.link(root)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.075)); b = bpy.context.active_object; b.name = "PRD_hero_Body"
for c in b.users_collection: c.objects.unlink(b)
col.objects.link(b); b.scale = (0.07, 0.009, 0.15); bpy.ops.object.transform_apply(scale=True)
bv = b.modifiers.new("Bevel", "BEVEL"); bv.width = 0.002; bv.segments = 3; bv.harden_normals = True
b.modifiers.new("WN", "WEIGHTED_NORMAL")
for p in b.data.polygons: p.use_smooth = True
b.data.materials.append(M.get("MAT_GlossBlack")); b.parent = root
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "models", "hero.blend"))
print("HERO OK")
