---
name: debugging-root-cause
description: A proven, evidence-first method for finding and fixing bugs at the root cause in any stack, such as code, scripts, renders, builds, servers, Windows or Linux boxes. Reproduce first, look at the real output, fix at the source, keep numbered backups, verify on the real artifact, and record the lesson in MEMORY.md. Use it when the user says "fix this bug", "it's broken", "why does this fail", "debug", "it worked yesterday", "flaky", "wrong output", "error code", or pastes a stack trace or a bad screenshot.
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Debugging to the root cause

You get a bug that is reproduced, explained, fixed where it starts, and proven fixed on the real output: the rendered frame, the deployed page, the actual log. The lesson is also written down so it never costs time twice. The standard is a written chain: **symptom → evidence → root cause → fix → proof**. Every link is something the user can check.

This method was used on paid render, deploy and infrastructure work. The six rules below are non-negotiable.

1. **Reproduce first.** No reproduction means no fix, only a guess.
2. **Look at the real output.** Open the screenshot, the rendered frame or the full log. Never assume from code what the output "must" be.
3. **Fix the root cause, where it lives.** Don't patch the symptom downstream.
4. **Keep a numbered backup before every change.** Use `file.001`, `file.002` and so on, or a git commit. Never overwrite the only good copy.
5. **Verify on the real artifact.** Re-render, re-deploy, re-run the real job. A passing unit test isn't enough when the bug was in the output.
6. **Write the lesson into the project `MEMORY.md`**: the symptom, the cause, the fix, and how to spot it next time.

## Intake

Ask only what you can't find out yourself. Defaults apply when the user says "you decide".

1. **What did you expect, and what happened instead?** Default: infer from the error text, then confirm it in one line.
2. **How do I trigger it?** Give the exact command, URL, input file or click path. Default: try the most recent command in the shell history or the CI log.
3. **When did it last work?** Default: find the last good commit or backup and bisect from there.
4. **Where does it run?** Name the machine, OS, shell, environment and versions. Default: collect them yourself (see Workflow step 1).
5. **What must not be touched?** Production data, the only copy of a file, a live server. Default: treat everything as production and back up first.

## Output levels

- **quick:** reproduce it, find a one-line cause, fix it, verify it, and add a one-line note in MEMORY.md.
- **standard (default):** all of quick, plus the evidence (log lines, frames, diffs), a backup list and a regression check.
- **detailed:** all of standard, plus a bisect or minimal reproduction, a regression test, and a check for the same bug pattern elsewhere in the codebase.
- **expert:** all of detailed, plus a postmortem (timeline, contributing factors, prevention), a guard such as a test, lint rule, assertion or monitor, and a runbook entry.
- **Audience:**
  - `beginner`: explain each step and why it matters
  - `pro`: terse evidence chain
  - `client-ready`: impact, cause in plain words, what was done, how it's prevented

## Workflow

1. **Capture the environment** before you change anything:
   `uname -a; echo $SHELL; git rev-parse --short HEAD; git status --short`, plus the tool versions (`node -v`, `python3 -V`, `docker version`, `blender -v`). On Windows, use `ver`, `$PSVersionTable` and `whoami /groups`. Save the output to `debug/<date>-env.txt`.
2. **Reproduce it, and make the reproduction cheap.** Get the failure into a single command. Shrink the input until it still fails, for example 1 frame instead of 300, 1 page instead of the whole site, 1 row instead of the full CSV. Record the exact command in `debug/<date>-repro.md`. If it's intermittent, run it 20 times in a loop and count the failures. A 1-in-20 failure needs 20+ clean runs before you can call it fixed.
3. **Look at the real output.**
   - **Logs:** read the first error, not the last. Later errors are usually fallout. Use `grep -n -m1 -iE 'error|fatal|exception'`.
   - **Visual output:** open the frames or screenshots yourself. Make a contact sheet when there are many frames. Check the first, the middle and the last.
   - **Files:** compare sizes, checksums and `diff` against a known-good file. A file far smaller than its siblings is a red flag.
   - **Exit codes and stderr:** capture both. A script that "worked" may have exited 0 after printing a warning that mattered.
4. **Form one hypothesis at a time and test it to falsify it.** Write it as "If X is the cause, then changing Y will make the failure disappear or move." Change one variable per run.
5. **Bisect when you know a good version.** Use `git bisect start <bad> <good>`, then `git bisect run ./test.sh`. Exit 0 means good, 1–127 means bad, and **125 means skip** (use it for builds that don't compile). Without git, bisect the numbered backups or the config halves.
6. **Find the root cause.** Ask "why" until the answer is a decision or a mechanism you can change: a wrong assumption in code, a config default, or an environment difference. Stop at the layer you own. If it's a vendor bug, document a workaround.
7. **Back up, then fix at the root.** Run `scripts/numbered_backup.sh <file>` (it makes `<file>.NNN` and never overwrites), or commit to git. Make the smallest change that removes the cause. Don't bundle refactors with it.
8. **Verify on the real artifact.** Re-run the original reproduction command, then the real job: the full render range, the deploy, or the production-like run. Show the evidence: the log excerpt, the frame, or the HTTP response.
9. **Check for regressions.** Run the test suite and the neighbouring features. For data changes, verify counts and checksums before anything destructive. Deletion and cleanup happen only **after** a clean verify.
10. **Write the lesson** into the project `MEMORY.md` under "Decisions" or "Log", using the template in `references/lesson-template.md`. Add a guard if it's cheap, such as an assertion, a test or a pre-flight check.

## Quality bar

- [ ] The reproduction command is recorded and fails before the fix.
- [ ] The evidence is real output (a log line, a frame, a response or a diff), not reasoning alone.
- [ ] The root cause is stated as a mechanism ("X does Y when Z"), not as "it was flaky".
- [ ] A backup or commit exists from before the change, and its path or hash is listed.
- [ ] The fix is at the source layer, with no downstream masking (no `|| true`, no swallowed exceptions, no retry-until-green).
- [ ] The same reproduction now passes. Intermittent bugs pass N ≥ 20 consecutive runs.
- [ ] The real artifact is verified (full render, deployed URL or production-like run).
- [ ] The tests pass, and a regression test was added at `detailed` level and above.
- [ ] Nothing destructive ran before a clean verify.
- [ ] `MEMORY.md` has the lesson: symptom, cause, fix, and how to spot it.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Fixing what the code "should" output | Reading code instead of output | Open the artifact. In one render job, every frame was magenta: a time-remap was also remapping image-sequence lookups. That was only visible by looking at the frames. Fix: scale the keyframes instead of remapping time. |
| A verifier reports false failures, so the team ignores it | The comparison counts noise, for example `rsync` "skipping non-regular file" lines for symlinks counted as differences | Filter the known-benign lines explicitly and keep real differences fatal. Only delete after a clean verify. |
| "Works in my terminal, fails over SSH" | Non-interactive sessions get a different environment. Windows OpenSSH sessions may not see the **User** PATH. | Compare `env` and `PATH` inside the failing session. Put the tool on the **Machine** PATH and restart `sshd`, or call it by its absolute path. |
| `.ps1` blocked over SSH | The PowerShell execution policy applies to scripts, not to executables | Call the `.exe` directly, or use `powershell -ExecutionPolicy Bypass -File x.ps1` for one process only. Never weaken the machine policy. |
| An OS tool fails with a generic code (DISM `0x8000ffff`) | Hidden state, such as a pending reboot | Check for a pending reboot (`references/platform-gotchas.md`) and reboot first. Then read `C:\Windows\Logs\DISM\dism.log`. |
| CLI args arrive as one string in zsh | zsh doesn't word-split unquoted `$var` | Use an array `args=(--a 1 --b 2); cmd "${args[@]}"`, or `${=var}`. |
| Two changes at once, then you can't tell which helped | Impatience | Change one variable per run, and log each run. |
| Retry loops hide the bug | Treating symptoms | Retry only after the cause is known and is truly transient, and log every retry. |
| Overwrote the last good file while fixing | No backup habit | Make a numbered backup before every change, without exception. |

## Verify before done

Show the user:
1. The reproduction command, and its failing output from before the fix (an excerpt).
2. The backup path or commit hash.
3. The diff of the fix.
4. The same command passing, plus the real-artifact proof (a frame, URL response, job log or checksum list).
5. The test-suite result.
6. The `MEMORY.md` lines you added.

If any of these is missing, say "not verified" and say which one.

## Handover

- The fix (a commit or patched files), the backup list, and `debug/<date>-repro.md` (the reproduction and its evidence).
- The lesson entry in `MEMORY.md`. A regression test or guard at `detailed`+.
- At `expert`: a postmortem (`references/lesson-template.md`, long form).
- At `client-ready`: a 5-line summary (impact, cause, fix, proof, prevention).

## Examples

1. "My render has magenta frames from shot 3 onwards, fix it." → The agent renders a single frame to reproduce it and opens it. It finds the remap side effect, backs up the `.blend` as `.004`, applies the fix, re-renders the first, middle and last frames, shows them, and logs the lesson.
2. "This deploy script works locally but fails in CI with 'command not found'." → The agent diffs the environments, shows `PATH` inside the CI job, fixes the install step or the absolute path at the source, gets a green run with the log excerpt, and writes a MEMORY note.
3. "The backup verify says 400 files differ but I think they're fine." → The agent inspects the differing lines and finds symlink notices. It tightens the filter so that real differences still fail, re-runs to get a clean result, and only then allows the cleanup.
4. "It worked last week; now the tests fail. Find out why." → The agent runs `git bisect run` with skip code 125 for broken builds, names the culprit commit, and adds a minimal fix and a regression test.

## References

- `references/method.md`: the full method, hypothesis log format, bisect recipes, and techniques for intermittent and flaky bugs. Read it at `detailed`+.
- `references/platform-gotchas.md`: shell, SSH, Windows, PowerShell and WSL traps with fixes. Read it when the bug changes between machines or sessions.
- `references/lesson-template.md`: the MEMORY.md lesson entry and the postmortem template.
- `references/sources.md`: the sources.
- `scripts/numbered_backup.sh`: makes a numbered backup copy (`file.001`, `file.002`, …) and never overwrites.
