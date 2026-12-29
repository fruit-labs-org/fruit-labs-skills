---
name: 3d-human-motion
description: Makes a person move believably in Blender by reusing recorded motion instead of hand-keying. Covers choosing and licensing mocap (BVH), retargeting to a different rig, blending clips, fixing feet and hands with IK, and number checks for foot sliding, floor penetration, pose jumps and body, clothing and prop collisions. Use it when the user asks to make a character walk, sit, pick something up, use mocap, retarget an animation, apply BVH or Mixamo motion, or says the feet slide, the character floats, or arms go through the body.
license: MIT
metadata:
  author: Fruit Labs
  domain: 3d-artist
  level: starter
  version: 1.0.0
  last_verified: 2026-12-29
---

# Human motion in Blender

You get a moving person whose weight reads right: feet stay planted, nothing passes through anything, and the motion came from a real recording with a licence you can publish under. Recorded motion carries the walk; physics and IK only correct contact. Camera and product animation is in `3d-animation`; props and cloth sims are in `3d-physics-sim`.

## Intake

| Question | Default |
|---|---|
| What does the person do, for how long? | Split into small moves (walk, stop, turn, reach, sit) |
| Which character and rig? | The existing one; otherwise a human rig such as MPFB |
| Will it be published or sold? | Yes: only motion whose licence allows it |
| Close-up or wide? | Wide: clip plus foot fix; close-up: also hands, face and cloth |
| Props, seats, other people? | Each is listed as an obstacle for the collision check |

## Output levels

- **quick**: one clip retargeted and checked, with problem frames listed.
- **standard** (default): clips blended, feet and hands fixed, all checks passing, proof frames.
- **detailed**: standard plus cloth and hair collision, secondary motion, camera-specific fixes.
- **expert**: detailed plus physics-based correction or a trained controller, and a cost comparison of methods.
- **Audience:** `beginner` explains rigs and retargeting; `pro` gets bone maps and numbers; `client-ready` gets a preview clip.

## Workflow

1. **Break the action** into moves and write each with its frame range.
2. **Find clips first.** Never key a whole body by hand. Check licence, file size and hardware need before downloading anything; record source and credit line. Never overwrite the original rig or clips.
3. **Compare the ways** and take the fastest that looks right: clip as it is; clip + retarget + IK; clip + physics; from scratch (last).
4. **Prepare the character.** Real height, scale applied, feet on the floor. Bake shape keys and set height **before** making clothes, eyes, hair or rig, or they will not match the evaluated body. Mask hidden skin under clothes so it cannot poke through.
5. **Retarget** (names always differ between skeletons):
   `blender -b character.blend --python scripts/retarget.py -- --target Rig --bvh walk.bvh --bvh-scale 0.01 --map map.json --save out.blend`
   Map format, rest pose and root handling: `references/retargeting.md`. A dedicated retarget add-on is fine too; the checks below still apply.
6. **Blend** clips in the NLA editor with overlaps of about 8–15 frames, matching foot phase (left foot down to left foot down), then bake.
7. **Fix contact with IK.** Pin each planted foot for its contact frames, ease in and out; put hands on props with a target empty. Fix the hips if a leg over-stretches.
8. **Check in numbers**:
   `blender -b out.blend --python scripts/motion_check.py -- --armature Rig --feet foot.L,foot.R --meshes Body,Shoe.L,Shoe.R --obstacles Chair`
   Also check joint limits and hand-to-object distance on contact frames.
9. **Look.** Numbers miss things: view from the camera and from the side, correct, run the checks again.

## Quality bar

- [ ] Motion source and licence written down; credit given where required.
- [ ] `motion_check.py` exit 0 with shoes and body listed in `--meshes`.
- [ ] No planted foot travels more than 0.5 cm per frame.
- [ ] No knee or elbow bends backwards or passes its limit.
- [ ] Mesh overlap audit covers body, hair, clothes, shoes, obstacles and other people.
- [ ] Hands touch held objects on every contact frame.
- [ ] Every movement has a visible cause; nothing floats.

## Common mistakes

- **Trusting bone-distance checks.** They miss a nose in a wall or a shoe through an arm. Test the evaluated meshes (`BVHTree.overlap`).
- **Adding shape keys or scaling after rigging.** Body and clothes end up different heights.
- **Ignoring rest pose.** A-pose motion on a T-pose rig bends every limb. Correct rest directions.
- **Elbows that already bend at rest.** Some rigs rest at about 45°; adding the clip's bend doubles it.
- **Finger curl on a guessed axis.** Compute it from the finger direction crossed with the palm normal.
- **Colliders left at the world origin.** Set each rigid body mesh's origin to its bounds first, or props fall through.
- **Cloth that falls too slow or fast.** Fall acceleration depends on solver quality; run a free-fall test at your setting and correct gravity.
- **Using a sample clip as a walk.** Some walk backwards or sideways. Preview before retargeting.
- **Non-commercial or research-only data in a published film.**

## Verify before done

1. Show the retarget line (`RETARGET OK ...`) and the bone map.
2. Show `motion_check.py` output with exit 0.
3. Render the contact and highest-bend frames and look at them, from camera and side.
4. State the motion source and licence.

## Handover

- New numbered `.blend` with baked keys, the bone map, check output, source and credit lines, preview clip.

## Examples

1. "Make my character walk across the room and sit down." Finds two clips, retargets, blends, pins feet, checks against the chair.
2. "Apply this BVH to my rig; it looks twisted." Builds the map, fixes rest-pose directions and scale.
3. "His feet are sliding." Runs the check, pins contact frames with IK, reruns.

## References

- `references/retargeting.md`: map, rest pose, root motion, motion sources.
- `references/sources.md`: official docs.
- Scripts: `retarget.py`, `motion_check.py`. Tested on Blender 5.3 with synthetic rigs and a small BVH; try them on a short range of your own rig first.
