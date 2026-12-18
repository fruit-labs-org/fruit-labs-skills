"""Scene assembly helpers shared by every scene agent. Use inside headless Blender only:

    import sys, os; sys.path.insert(0, os.path.join(<project root>, "lib"))
    import assemble as A
    A.open_world()                       # opens models/world.blend (studio, lights, render settings)
    root = A.add_model("hero")           # appends collection PRD_hero from models/hero.blend, returns its root empty
    A.set_range(481, 720)                # global shot frames from docs/SHOTS.md; adds HANDLES each side
    A.save_scene("s03")                  # scenes/s03.blend + numbered copy scenes/s03_NN.blend, output render/s03/######

Conventions (keep in sync with AGENTS.md):
- 1 Blender unit = 1 m, real product dimensions, product stands on Z=0, front faces -Y.
- Collections PRD_<model> with one root empty PRD_<model>_root; studio objects STU_*, lights L_*, cameras CAM_*.
- Shared materials are named MAT_* and live in lib/mats.py; appending a model must not create MAT_*.001 copies.
- The scene is always called "Scene" (the farm job renders the scene with that name).
The project root is this file's parent folder, so the project can move without edits.
"""
import bpy, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HANDLES = 8


def path(*p):
    return os.path.join(ROOT, *p)


def obj(name):
    return bpy.data.objects[name]


def open_world(world="world.blend"):
    """Open the shared world file. It holds the studio, lights, render settings and the camera rig."""
    bpy.ops.wm.open_mainfile(filepath=path("models", world))
    return bpy.context.scene


def dedupe_materials(keep_unique=()):
    """Appending brings MAT_X.001 copies of materials already in the file: remap them to the original.
    keep_unique: base names that must stay per-object (for example a screen with its own image sequence)."""
    n = 0
    for m in list(bpy.data.materials):
        base, _, num = m.name.rpartition(".")
        if base and num.isdigit() and base in bpy.data.materials and base not in keep_unique:
            m.user_remap(bpy.data.materials[base]); bpy.data.materials.remove(m); n += 1
    return n


def append_collection(blend, cname):
    with bpy.data.libraries.load(blend, link=False) as (src, dst):
        if cname not in src.collections:
            raise KeyError(f"{cname} not in {blend} (has {list(src.collections)})")
        dst.collections = [cname]
    col = dst.collections[0]
    bpy.context.scene.collection.children.link(col)
    return col


def add_model(name, suffix=None, blend=None):
    """Append collection PRD_<name> from models/<name>.blend and return its root empty PRD_<name>_root.
    suffix: for a second copy, objects and the collection get _<suffix>."""
    col = append_collection(blend or path("models", f"{name}.blend"), f"PRD_{name}")
    if suffix:
        col.name = f"PRD_{name}_{suffix}"
        for o in col.all_objects:
            base = o.name.rsplit(".", 1)[0] if o.name.rsplit(".", 1)[-1].isdigit() else o.name
            o.name = f"{base}_{suffix}"
    dedupe_materials()
    roots = [o for o in col.all_objects if o.parent is None]
    return next((o for o in roots if o.name.startswith(f"PRD_{name}_root")), roots[0] if roots else None)


def set_range(first, last, handles=HANDLES):
    """Shot frames are GLOBAL (docs/SHOTS.md). Render range = first-handles .. last+handles."""
    sc = bpy.context.scene
    sc.frame_start = max(1, first - handles); sc.frame_end = last + handles
    return sc.frame_start, sc.frame_end


def fcurves(action):
    """Blender 5 layered actions: layers -> strips -> channelbags -> fcurves (action.fcurves is gone)."""
    if hasattr(action, "layers"):
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    yield from bag.fcurves
    else:
        yield from action.fcurves


def ease_keys(o, data_path, keys, interpolation="BEZIER"):
    """keys: [(frame, value), ...]. Bezier with auto-clamped handles: weighted, no overshoot."""
    for f, v in keys:
        setattr(o, data_path, v); o.keyframe_insert(data_path, frame=f)
    for fc in fcurves(o.animation_data.action):
        if fc.data_path == data_path:
            for kp in fc.keyframe_points:
                kp.interpolation = interpolation
                kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
            fc.update()


def save_scene(tag):
    """Save scenes/<tag>.blend plus a numbered copy scenes/<tag>_NN.blend; frames go to render/<tag>/######."""
    sc = bpy.context.scene
    assert sc.name == "Scene", "the farm job renders the scene named 'Scene'"
    for l in bpy.data.lights:        # lights shining through transmissive glass speckle screens
        if hasattr(l, "transmission_factor"):
            l.transmission_factor = 0.0
    os.makedirs(path("scenes"), exist_ok=True)
    sc.render.filepath = path("render", tag, "######")
    n = len(glob.glob(path("scenes", f"{tag}_[0-9][0-9].blend"))) + 1
    bpy.ops.wm.save_as_mainfile(filepath=path("scenes", f"{tag}_{n:02d}.blend"), copy=True, compress=True)
    bpy.ops.wm.save_as_mainfile(filepath=path("scenes", f"{tag}.blend"), compress=True)
    print("SAVED", path("scenes", f"{tag}.blend"), "copy", n)
    return path("scenes", f"{tag}.blend")


def proof(tag, frames, percent=50):
    """Render proof stills to previews/<tag>_fNNNNN.png. Look at every one before reporting done."""
    sc = bpy.context.scene; old = (sc.render.filepath, sc.render.resolution_percentage)
    os.makedirs(path("previews"), exist_ok=True); sc.render.resolution_percentage = percent
    out = []
    for f in frames:
        sc.frame_set(f); sc.render.filepath = path("previews", f"{tag}_f{f:05d}.png")
        bpy.ops.render.render(write_still=True); out.append(sc.render.filepath)
    sc.render.filepath, sc.render.resolution_percentage = old
    print("PROOFS", out)
    return out
