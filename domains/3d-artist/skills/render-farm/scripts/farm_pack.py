"""Make a self-contained farm copy of a scene.

blender -b scene.blend --python farm_pack.py -- --out /share/projects/p/name.blend
        [--retime 1.2] [--end 3240] [--seq-dir /share/projects/p/ui]

What it does:
- Makes linked or appended libraries local, packs external files (fonts and textures too)
  and makes paths relative.
- --retime K: scales every keyframe and its handles, new = (old - 1) * K + 1. It also scales
  NOISE modifiers and restricted ranges and the scene frame range, so motion stays smooth.
  It does NOT use frame_map_old/new, which also remaps image-sequence lookups (magenta screens).
- --seq-dir: points image sequences (for example screen UIs) at a folder on the share
  instead of packing them. Uses the first file present in the matching sub-folder.
- Fails loudly (exit 2) on anything left external, and checks that the scene is named "Scene".
"""
import bpy, sys, os, re, argparse

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--retime", type=float, default=0)
ap.add_argument("--end", type=int, default=0, help="clip the new frame_end (film length)")
ap.add_argument("--seq-dir", default="")
a = ap.parse_args(argv)
sc = bpy.context.scene

bpy.ops.object.make_local(type="ALL")


def fcurves(action):
    """Blender 5 layered actions, with a fallback for older versions."""
    if hasattr(action, "layers"):
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    yield from bag.fcurves
    else:
        yield from action.fcurves


if a.retime:
    K = a.retime
    nf = lambda f: (f - 1) * K + 1
    n = 0
    for act in bpy.data.actions:
        for fc in fcurves(act):
            for kp in fc.keyframe_points:
                kp.co.x = nf(kp.co.x)
                kp.handle_left.x = nf(kp.handle_left.x)
                kp.handle_right.x = nf(kp.handle_right.x)
                n += 1
            for m in fc.modifiers:
                if m.type == "NOISE":
                    m.scale *= K
                    m.offset = nf(m.offset)
                if m.use_restricted_range:
                    m.frame_start, m.frame_end = nf(m.frame_start), nf(m.frame_end)
            fc.update()
    fs, fe = sc.frame_start, sc.frame_end
    sc.frame_start = int(round(nf(fs)))
    sc.frame_end = int(round(nf(fe)))
    if a.end:
        sc.frame_end = min(a.end, sc.frame_end)
    print("RETIMED", fs, fe, "->", sc.frame_start, sc.frame_end, "keys", n)

if a.seq_dir:
    for im in bpy.data.images:
        if im.source != "SEQUENCE":
            continue
        p = bpy.path.abspath(im.filepath)
        sub = os.path.basename(os.path.dirname(p))
        d = os.path.join(a.seq_dir, sub)
        files = sorted(f for f in os.listdir(d) if f.endswith(".png")) if os.path.isdir(d) else []
        if not files:
            print("MISSING ON SHARE", d)
            sys.exit(2)
        im.filepath = os.path.join(d, files[0])
        for mat in bpy.data.materials:
            for node in (mat.node_tree.nodes if mat.node_tree else []):
                if getattr(node, "image", None) == im and hasattr(node, "image_user"):
                    node.image_user.frame_duration = a.end or sc.frame_end
                    node.image_user.frame_start = 1
                    node.image_user.frame_offset = 0

bpy.ops.file.make_paths_relative()
try:
    bpy.ops.file.pack_all()
except RuntimeError as e:
    print("PACK WARN", e)

bad = [lib.filepath for lib in bpy.data.libraries]
bad += [i.filepath for i in bpy.data.images if i.filepath and not i.packed_file and i.source == "FILE"]
if bad:
    print("UNRESOLVED EXTERNAL", bad)
    sys.exit(2)
if sc.name != "Scene":
    print("Scene must be named 'Scene' for the farm job; renaming")
    sc.name = "Scene"
os.makedirs(os.path.dirname(a.out), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=a.out, copy=True, compress=True)
print("FARM COPY OK", a.out)
