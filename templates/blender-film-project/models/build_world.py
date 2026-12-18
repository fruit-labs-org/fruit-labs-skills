"""Build models/world.blend: dark studio, lights, softbox strips, camera rig, render settings. Headless:
  blender -b --factory-startup --python models/build_world.py
Replace the studio with the film's real set; keep the names (STU_*, L_*, CAM_Main, CAM_Target)."""
import bpy, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "lib"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.name = "Scene"; col = sc.collection


def mat(name, base, rough, coat=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = (1, 1, 1, 1); b.inputs["Emission Strength"].default_value = emit
    return m


bpy.ops.mesh.primitive_plane_add(size=20); fl = bpy.context.active_object; fl.name = "STU_Floor"
fl.data.materials.append(mat("MAT_STU_Floor", (0.012, 0.012, 0.014), 0.22, 0.6))
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=4, depth=4, location=(0, 0, 2), end_fill_type="NOTHING"); wl = bpy.context.active_object
wl.name = "STU_Backdrop"
for p in wl.data.polygons: p.flip()
wl.data.materials.append(mat("MAT_STU_Wall", (0.035, 0.037, 0.042), 0.8))
w = bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.004, 0.006, 1)
tgt = bpy.data.objects.new("CAM_Target", None); col.objects.link(tgt); tgt.location = (0, 0, 0.08)
for nm, loc, e, size, c in (("L_Key", (0.6, -0.8, 0.8), 90, 0.5, (1, 1, 1)), ("L_RimL", (-0.9, 0.5, 0.4), 50, 0.3, (0.7, 0.8, 1)),
                            ("L_RimR", (0.9, 0.6, 0.35), 40, 0.3, (1, 0.85, 0.7)), ("L_Top", (0, 0, 1.1), 40, 0.9, (1, 1, 1))):
    d = bpy.data.lights.new(nm, "AREA"); d.energy = e; d.size = size; d.color = c
    o = bpy.data.objects.new(nm, d); col.objects.link(o); o.location = loc
    t = o.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
for nm, loc, rot, sx, sy in (("STU_StripL", (-0.9, -0.2, 0.4), (0, 90, 20), 0.07, 0.7), ("STU_StripR", (0.9, -0.1, 0.4), (0, 90, -20), 0.07, 0.7),
                             ("STU_StripFront", (-0.25, -1.6, 0.75), (70, 0, -10), 0.9, 0.12)):  # reflects in front faces
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=[math.radians(r) for r in rot]); s = bpy.context.active_object
    s.name = nm; s.scale = (sx, sy, 1); s.data.materials.append(mat("MAT_" + nm, (0, 0, 0), 1, emit=8))
    s.visible_camera = False; s.visible_shadow = False
cd = bpy.data.cameras.new("CAM_Main"); cd.lens = 85; cd.dof.use_dof = True; cd.dof.focus_object = tgt; cd.dof.aperture_fstop = 4
cam = bpy.data.objects.new("CAM_Main", cd); col.objects.link(cam); sc.camera = cam; cam.location = (0.35, -1.1, 0.3)
t = cam.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 32; sc.eevee.use_raytracing = True
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
sc.render.resolution_x, sc.render.resolution_y, sc.render.fps = 3840, 2160, 30
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_depth = "16"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "models", "world.blend"))
print("WORLD OK")
