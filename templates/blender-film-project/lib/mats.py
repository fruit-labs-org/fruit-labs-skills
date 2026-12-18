"""Shared materials: every model and scene script imports this, so all units match.

    import mats as M; m = M.get("MAT_BrushedSteel")

get() returns an existing material of that name (safe after appends) or builds it. Add the product's
real materials here once (colours from the official product images), never per scene.
"""
import bpy

SPECS = {
    # name: (base RGB linear, metallic, roughness, coat, transmission, ior)
    "MAT_BrushedSteel": ((0.60, 0.60, 0.62), 1.0, 0.22, 0.0, 0.0, 1.45),
    "MAT_Gunmetal":     ((0.022, 0.023, 0.025), 0.45, 0.36, 0.25, 0.0, 1.45),
    "MAT_GlossBlack":   ((0.006, 0.006, 0.007), 0.0, 0.06, 1.0, 0.0, 1.45),
    "MAT_MattePlastic": ((0.03, 0.03, 0.032), 0.0, 0.55, 0.0, 0.0, 1.45),
    "MAT_Rubber":       ((0.02, 0.02, 0.02), 0.0, 0.6, 0.0, 0.0, 1.45),
    "MAT_Glass":        ((0.95, 0.97, 1.0), 0.0, 0.02, 0.0, 1.0, 1.5),
}


def get(name):
    m = bpy.data.materials.get(name)
    if m:
        return m
    base, met, rough, coat, trans, ior = SPECS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Metallic"].default_value = met
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    if trans:
        m.use_raytrace_refraction = True      # EEVEE glass is opaque/black without this
        m.surface_render_method = "DITHERED"
    return m
