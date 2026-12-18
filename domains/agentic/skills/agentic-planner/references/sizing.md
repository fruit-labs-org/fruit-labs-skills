# Sizing tasks, waves and gates

## One task = one agent session
A session ends when its context fills, a usage limit hits, or the agent drifts. Size tasks so that each one ends with a proof before that happens.

| Size | Agent time | Typical scope | Proof |
|---|---|---|---|
| S | < 30 min | One config, one benchmark, one small component, one doc | A command's output |
| M | 30–90 min | One module, one screen, one model, a music bed | Tests and a screenshot or still |
| L | 90–180 min | Two related units, a scene with several assets | Proofs per unit plus a self-review |
| XL | — | Split it | — |

Split points: wherever a proof can exist (a model before its scene, an API before its UI).

## Wave width
- The width is the number of tasks in a wave. It's limited by the smallest of these three:
  1. **Contract maturity:** a weak contract means more misfit units. Start with fewer agents.
  2. **Machine capacity:** heavy jobs (renders, builds, model runs) need about one machine each. In a real build, 6 agents previewing at once pushed a laptop's load past 100. Send previews to a second machine, or cap it.
  3. **Review capacity:** the human must look at every proof. Six proofs per gate is comfortable on one contact sheet. Twenty is not.
- Proven shape: Wave 2 with about 6 agents, one unit each (each model, studio and look, benchmark, environment, audio prep). Wave 3 with about 4 agents, two units each, each unit in its own file with handles.

## Gates
Put a human gate before every step that is:
- **expensive:** long renders, big compute, paid generation
- **irreversible:** deploys, data migrations, sending or publishing
- **taste-driven:** look, typography, voice, copy

Proven gate ladder for visual work: storyboard contact sheet → real stills → stills with titles/text on → the expensive run (only after an explicit "go").

## Dependency hygiene
- Depend on the **contract files**, not on another agent's in-progress work, wherever you can.
- If B needs A's output, A's acceptance must name the exact file B reads.
- Keep shared files (contract, shared module, assembly) owned by the lead. Others propose changes in their report.

## Estimating total time
- Wall time ≈ sum over waves of (longest task in the wave) + gate wait times.
- Gate waits often dominate. Batch proofs so each gate is one review, not five.
