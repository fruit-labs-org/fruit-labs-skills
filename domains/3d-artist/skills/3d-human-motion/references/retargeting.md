# Retargeting

## Bone map
    {"root": "pelvis",
     "bones": {"pelvis": "Hips", "spine_01": "Spine", "thigh_l": "LeftUpLeg", "calf_l": "LeftLeg", "foot_l": "LeftFoot"}}
Keys are target bones, values source bones. Map hips, spine chain, neck, head, clavicles, arms, hands, legs, feet, toes. Leave twist and face bones out. List bone names with `[b.name for b in obj.data.bones]`.

## Order of fixes
1. Both rigs face the same way and stand on z = 0, object rotation applied.
2. Rest pose: the script aligns each target bone's rest direction to the source's (A-pose against T-pose). It does not fix bone roll differences of hands: check wrists.
3. Lengths: rotations are copied, hip travel is scaled by hip height. Step length follows leg length.
4. Root motion: decide whether travel stays on the hips or moves to a root bone or the object. Never both.
5. Foot sliding: IK pins.

## Frame rate
The script keys one source frame per scene frame. If the clip is 60 or 120 fps and the scene is 30, scale the action first (or import with the NLA strip scaled), otherwise the motion plays in slow motion.

## Motion sources (read each licence yourself, at the time of use)
| Source | Note |
|---|---|
| 100STYLE | BVH locomotion in many styles; CC BY 4.0, credit required |
| Mixamo | Clips through an Adobe account; read Adobe's current terms |
| University mocap databases, dataset collections | Terms vary; many mixed datasets are research only |
| Sample clips bundled with physics controllers | Often test-only; do not publish without checking |

## Physics controllers
Use physics to correct contact and balance, not to create the walk. Trained controllers only behave within the body weight and proportions they were trained for.
