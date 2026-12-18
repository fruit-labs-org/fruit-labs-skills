"""Build a hard-surface product body from real dimensions (mm), with bevels, optional subdivision,
weighted normals and a PBR material. Headless only:

  blender -b --factory-startup --python product_from_spec.py -- spec.json /abs/out.blend [--render /abs/still.png --percent 25]

spec.json (all sizes in millimetres; scene units are metres, 1 BU = 1 m):
{
  "name": "PRD_Body",
  "shape": "rounded_box" | "cylinder" | "capsule",
  "width_mm": 70, "depth_mm": 9, "height_mm": 150,       # X, Y, Z  (cylinder: width = diameter)
  "corner_radius_mm": 8,                                  # rounded_box: plan-view corner radius
  "edge_bevel_mm": 0.6,                                   # visible chamfer/fillet on every hard edge
  "detail": "simple" | "detailed",                        # detailed = support loops + subdivision level 2
  "material": {"base": [0.02,0.02,0.022], "metallic": 0.0, "roughness": 0.35, "coat": 0.4},
  "parts": [ {"name": "PRD_Button", "shape": "rounded_box", "width_mm": 2, "depth_mm": 1.2, "height_mm": 12,
              "corner_radius_mm": 0.6, "edge_bevel_mm": 0.2, "at_mm": [35.6, 0, 100], "rot_deg": [0, 0, 0],
              "material": {"base": [0.6,0.6,0.62], "metallic": 1, "roughness": 0.25}} ]
}
Parts: origin at their own centre, placed at at_mm (centre), rotated by rot_deg (XYZ Euler, degrees).
A cylinder's axis is Z; use rot_deg [90,0,0] for a camera ring on the back face (axis along Y).
Prints DIMS <name> <x> <y> <z> mm for every object, then BUILT. Origin = bottom centre, product stands on Z=0.
"""
import bpy, bmesh, json, math, os, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument("spec"); ap.add_argument("out")
ap.add_argument("--render", default=""); ap.add_argument("--percent", type=int, default=100)
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
MM = 0.001
spec = json.load(open(A.spec))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.name = "Scene"
sc.unit_settings.system = "METRIC"; sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "MILLIMETERS"


def pbr(name, m):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*m.get("base", [0.5, 0.5, 0.5]), 1)
    b.inputs["Metallic"].default_value = m.get("metallic", 0.0)
    b.inputs["Roughness"].default_value = m.get("roughness", 0.4)
    b.inputs["Coat Weight"].default_value = m.get("coat", 0.0)
    if m.get("transmission"):
        b.inputs["Transmission Weight"].default_value = m["transmission"]
        b.inputs["IOR"].default_value = m.get("ior", 1.5)
        mat.use_raytrace_refraction = True          # EEVEE: glass is black/opaque without this
        mat.surface_render_method = "DITHERED"
    return mat


def rounded_rect(bm, w, d, r, z, segs=8):
    r = max(0.0, min(r, w / 2 - 1e-6, d / 2 - 1e-6))
    pts = []
    for cx, cy, a0 in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90), (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for k in range(segs + 1):
            a = math.radians(a0 + 90 * k / segs)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
    return [bm.verts.new(p) for p in pts]


def body(p):
    w, d, h = p["width_mm"] * MM, p["depth_mm"] * MM, p["height_mm"] * MM
    bm = bmesh.new()
    shape = p.get("shape", "rounded_box")
    if shape == "cylinder":
        bmesh.ops.create_cone(bm, cap_ends=True, segments=96, radius1=w / 2, radius2=w / 2, depth=h)
        bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    elif shape == "capsule":
        bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=0.5)
        bmesh.ops.scale(bm, vec=(w, d, h), verts=bm.verts)
        bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    else:
        ring = rounded_rect(bm, w, d, p.get("corner_radius_mm", 0) * MM, 0.0)
        f = bm.faces.new(ring)
        ext = bmesh.ops.extrude_face_region(bm, geom=[f])
        bmesh.ops.translate(bm, vec=(0, 0, h), verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(p["name"]); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(p["name"], me); sc.collection.objects.link(o)
    bev_mm = p.get("edge_bevel_mm", 0.5)
    if bev_mm and shape != "capsule":
        bv = o.modifiers.new("Bevel", "BEVEL")
        bv.width = bev_mm * MM; bv.segments = 3 if p.get("detail") != "detailed" else 4
        bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(30)
        bv.harden_normals = True
    if p.get("detail") == "detailed":
        if bev_mm and shape != "capsule":
            bv.segments = 2; bv.profile = 1.0          # support loops that hold the edge under subdivision
        ss = o.modifiers.new("Subsurf", "SUBSURF"); ss.levels = 1; ss.render_levels = 2
    for poly in me.polygons:
        poly.use_smooth = True
    o.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL").keep_sharp = True
    o.data.materials.append(pbr("MAT_" + p["name"], p.get("material", {})))
    return o


root = body(spec)
for part in spec.get("parts", []):
    o = body(part)
    from mathutils import Matrix
    o.data.transform(Matrix.Translation((0, 0, -part["height_mm"] * MM / 2)))   # parts: origin at their centre
    o.location = [v * MM for v in part.get("at_mm", [0, 0, 0])]
    o.rotation_euler = [math.radians(a) for a in part.get("rot_deg", [0, 0, 0])]
    o.parent = root

# quick neutral studio so a proof still means something
bpy.ops.mesh.primitive_plane_add(size=4); fl = bpy.context.active_object; fl.name = "STU_Floor"
fl.data.materials.append(pbr("MAT_Floor", {"base": [0.02, 0.02, 0.022], "roughness": 0.3}))
H = max(spec["height_mm"], spec["width_mm"], spec["depth_mm"]) * MM
for nm, loc, e in (("L_Key", (H * 1.5, -H * 2, H * 2), 3.0), ("L_Rim", (-H * 2, H * 1.5, H * 1.2), 2.0)):
    ld = bpy.data.lights.new(nm, "AREA"); ld.size = H; ld.energy = e * (H / 0.15) ** 2
    lo = bpy.data.objects.new(nm, ld); sc.collection.objects.link(lo); lo.location = loc
    t = lo.constraints.new("TRACK_TO"); t.target = root; t.track_axis = "TRACK_NEGATIVE_Z"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.01, 0.012, 1)
cd = bpy.data.cameras.new("Cam"); cd.lens = 85
cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (H * 2.2, -H * 4.5, H * 1.4)
tgt = bpy.data.objects.new("CamTarget", None); sc.collection.objects.link(tgt); tgt.location = (0, 0, spec["height_mm"] * MM / 2)
t = cam.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.use_raytracing = True; sc.eevee.taa_render_samples = 32
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080

dg = bpy.context.evaluated_depsgraph_get()
for o in [root] + list(root.children):
    dx, dy, dz = (v / MM for v in o.dimensions)
    print(f"DIMS {o.name} {dx:.2f} {dy:.2f} {dz:.2f} mm  faces {len(o.evaluated_get(dg).data.polygons)}")
os.makedirs(os.path.dirname(os.path.abspath(A.out)), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.out))
print("BUILT", os.path.abspath(A.out))
if A.render:
    sc.render.resolution_percentage = A.percent
    sc.render.filepath = os.path.abspath(A.render)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", sc.render.filepath)
