"""Add a weighted, motion-control style camera move to a .blend and list every animated channel.
Works with Blender 5 layered (slotted) actions and falls back to legacy action.fcurves.

  blender -b scene.blend --python camera_move.py -- --move push|orbit|slide|crane --start 1 --end 120 \
      [--target OBJ] [--amount 0.35] [--lens 85] [--fstop 4] [--drift 0.0015] [--save /abs/out.blend] \
      [--render-frames 1,60,120 --render-dir /abs/dir --percent 25]

- Creates "Cam" + "CamTarget" if the scene has no camera; aims with a Track To constraint.
- --amount: push = fraction of distance moved in; orbit = degrees/100 (0.35 = 35 deg); slide/crane = metres.
- Bezier keys with AUTO_CLAMPED handles plus ease-in/out; never LINEAR (robotic) unless --linear.
- --drift adds tiny NOISE modifiers on location (metres), the "hand on a motion-control rig" feel.
- Prints KEYS <object> <data_path>[index] <n keys> for the whole file, so you can check it.
"""
import bpy, sys, math, os, argparse
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("--move", default="push", choices=["push", "orbit", "slide", "crane"])
ap.add_argument("--start", type=int, default=1); ap.add_argument("--end", type=int, default=120)
ap.add_argument("--target", default=""); ap.add_argument("--amount", type=float, default=0.35)
ap.add_argument("--lens", type=float, default=0); ap.add_argument("--fstop", type=float, default=0)
ap.add_argument("--drift", type=float, default=0.0); ap.add_argument("--linear", action="store_true")
ap.add_argument("--save", default=""); ap.add_argument("--render-frames", default="")
ap.add_argument("--render-dir", default=""); ap.add_argument("--percent", type=int, default=25)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
sc = bpy.context.scene


def fcurves(action):
    """Blender 4.4+/5.x: action.layers -> strips -> channelbags -> fcurves. Legacy: action.fcurves."""
    if hasattr(action, "layers") and len(action.layers):
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    yield from bag.fcurves
    elif hasattr(action, "fcurves"):
        yield from action.fcurves


cam = sc.camera
if cam is None:
    cd = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cd)
    sc.collection.objects.link(cam); sc.camera = cam; cam.location = (0, -3, 1)
tgt = bpy.data.objects.get(a.target) if a.target else None
if tgt is None:
    tgt = bpy.data.objects.get("CamTarget") or bpy.data.objects.new("CamTarget", None)
    if tgt.name not in sc.collection.objects and not tgt.users_collection:
        sc.collection.objects.link(tgt)
if not any(c.type == "TRACK_TO" for c in cam.constraints):
    t = cam.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
if a.lens: cam.data.lens = a.lens
if a.fstop:
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = a.fstop

p0 = cam.location.copy(); c = tgt.matrix_world.translation.copy()
if a.move == "push":
    p1 = p0 + (c - p0) * a.amount
elif a.move == "orbit":
    ang = math.radians(a.amount * 100); r = p0 - c
    p1 = c + Vector((r.x * math.cos(ang) - r.y * math.sin(ang), r.x * math.sin(ang) + r.y * math.cos(ang), r.z))
elif a.move == "slide":
    side = (c - p0).cross(Vector((0, 0, 1))).normalized(); p1 = p0 + side * a.amount
else:
    p1 = p0 + Vector((0, 0, a.amount))

keys = [(a.start, p0), (a.end, p1)]
if a.move == "orbit":   # orbit needs in-between keys or the path cuts the chord
    n = 4; ang = math.radians(a.amount * 100); r = p0 - c; keys = []
    for i in range(n + 1):
        t = i / n; th = ang * t
        keys.append((round(a.start + (a.end - a.start) * t),
                     c + Vector((r.x * math.cos(th) - r.y * math.sin(th), r.x * math.sin(th) + r.y * math.cos(th), r.z))))
for f, p in keys:
    cam.location = p; cam.keyframe_insert("location", frame=f)

for fc in fcurves(cam.animation_data.action):
    if fc.data_path != "location":
        continue
    for i, kp in enumerate(fc.keyframe_points):
        kp.interpolation = "LINEAR" if a.linear else "BEZIER"
        kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
        kp.easing = "AUTO"
    if a.drift and not any(m.type == "NOISE" for m in fc.modifiers):
        m = fc.modifiers.new("NOISE"); m.scale = 40; m.strength = a.drift * 2; m.phase = fc.array_index * 13.7
    fc.update()

for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action:
        for fc in fcurves(ad.action):
            print(f"KEYS {o.name} {fc.data_path}[{fc.array_index}] {len(fc.keyframe_points)} mods {[m.type for m in fc.modifiers]}")

if a.save:
    os.makedirs(os.path.dirname(os.path.abspath(a.save)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save), copy=True)
    print("SAVED", a.save)
if a.render_frames and a.render_dir:
    os.makedirs(a.render_dir, exist_ok=True); sc.render.resolution_percentage = a.percent
    for f in [int(x) for x in a.render_frames.split(",")]:
        sc.frame_set(f); sc.render.filepath = os.path.join(a.render_dir, f"cam_f{f:05d}.png")
        bpy.ops.render.render(write_still=True); print("RENDERED", sc.render.filepath)
