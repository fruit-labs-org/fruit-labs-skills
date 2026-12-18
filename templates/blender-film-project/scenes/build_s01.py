"""Scene S01 (example). One script per scene, rebuildable at any time. Headless:
  blender -b --python scenes/build_s01.py
Frames are GLOBAL from docs/SHOTS.md. Ends with set_range + save_scene (numbered copy) + proof stills."""
import os, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "lib"))
import assemble as A
FIRST, LAST = 1, 120                       # from docs/SHOTS.md
A.open_world()
root = A.add_model("hero")
root.rotation_euler.z = math.radians(-20)
A.ease_keys(root, "rotation_euler", [(FIRST, (0, 0, math.radians(-20))), (LAST, (0, 0, math.radians(25)))])
cam = A.obj("CAM_Main")
A.ease_keys(cam, "location", [(FIRST - 8, (0.35, -1.1, 0.3)), (LAST + 8, (0.22, -0.8, 0.22))])   # slow push-in
A.set_range(FIRST, LAST)
A.save_scene("s01")
if os.environ.get("PROOF", "1") == "1":
    A.proof("s01", [FIRST, (FIRST + LAST) // 2, LAST], percent=int(os.environ.get("PROOF_PCT", "50")))
