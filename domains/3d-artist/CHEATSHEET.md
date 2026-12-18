# 3D artist cheatsheet

## Scale and units
- Model in real units; metres for web/AR, millimetres for print. Apply scale before export.
- +Y up for glTF; check orientation after export.

## Lighting and materials
- Three-point or studio softbox rig first; add rim light for glass and metal.
- PBR only for web/AR: Principled BSDF with image textures; bake procedural nodes.

## Animation
- Plan on a beat grid; ease in and out; keep camera moves slow and motivated.

## Physics
- Check contact and stability on a short test before baking the full sim.

## Rendering
- Preview on EEVEE, finals on Cycles when light quality matters.
- Chunk farm renders (about 30 frames); GPU denoise on; no CPU workers.
- Render 1080p and upscale x2 for 4K only on big forms; text stays native 4K.
- Never judge an upscale at fit-to-screen; use 100% crops.

## 3D print
- Watertight, outward normals, no self-intersections.
- FDM walls are multiples of the nozzle width (1.2 mm for 0.4 mm); resin: follow the vendor minimum.
- Clearance between moving parts 0.5 mm or more.
- STL has no units; 3MF stores millimetres.

## Web 3D and AR
- Budget: 10 MB or less (aim 3 MB), 100k triangles, 10 materials, textures 2048 px.
- Provide GLB plus USDZ; test on a real iPhone and Android; serve over HTTPS.
- Pin the model-viewer version; add alt text and a poster.

## AR/VR
- Try a link (Quick Look, Scene Viewer, WebXR) before an app.
- Always provide a non-AR fallback; test on the lowest device.

## AR filters
- Meta Spark third-party effects ended 14 Jan 2025.
- Snapchat Lens Studio: zipped Lens 8 MB max (aim 2 MB); textures 2048 px; meshes 100k triangles (60k skinned).
- Test on low-end phones and diverse faces; allow review time.

## Delivery
- Ship masters, previews, check reports and the untouched source file.
- Verify by looking at the output, not only the exit code.
