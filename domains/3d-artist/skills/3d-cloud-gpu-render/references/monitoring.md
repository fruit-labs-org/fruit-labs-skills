# Monitoring, speed and time

## Processes per GPU
- Start from the test: 1, 2, 3, 4 processes and keep the fastest total. Each uses its own GPU memory (about 5 GB each in one Cycles job); stop near 80 % of memory.
- On one EEVEE machine 4 per card was best; 5 and 6 jammed the driver lock and total speed fell to about a quarter. On another job 3 beat 4.
- Jam signs: GPUs idle, `nvidia-smi` hangs, processes waiting. Stop the queue script (do not mass-kill many Blenders at once), restart with fewer.
- Do not poll `nvidia-smi` every second while jam-prone work runs; every 10 s is enough for a progress page.
- A process silent on its first frame for about 4 minutes, or 1–2 minutes later, should be restarted by the queue.

## Heavy moving meshes
Meshes over about 1 million faces that change every frame are built on the CPU. Motion blur steps 1 instead of 4 took one shot from 17 s to 5 s a frame with no visible change in a close-up. Compare before adopting.

## Measured, as guides only (one high-end consumer GPU, RTX 5090 class)
| Job | Frames per minute per GPU |
|---|---|
| Cycles 1080p, 192 samples, motion blur | about 45 |
| EEVEE 1440p, 64 samples | about 40–100; far lower for cloth or hair |
| Cycles 1440p, 64 samples | 3–60 s a frame per process; water volumes slowest |

Rough scaling for Cycles: time grows with samples and pixels, then add about 30 % for heavy scenes. Adaptive sampling often makes it better than linear. Older full films predict better than short tests: use the full-job average for time left, and say that heavy shots make it jump.

## Saving samples
Compare two settings on the same frame (FFmpeg `ssim`). In tests, 64 samples against 96–256 scored about 0.99 and looked the same. Check noise in dark and volume shots before choosing.
