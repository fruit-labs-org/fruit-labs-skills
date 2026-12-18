# The debugging method in depth

## 1. The evidence chain (write it as you go)
Keep `debug/<date>-repro.md` with this structure, and keep appending to it:
```
## Symptom      what the user sees, exact text or file
## Repro        single command; input; expected vs actual
## Env          OS, shell, versions, machine, commit
## Runs         numbered log, one variable changed per run
   R1  change: none            result: FAIL  evidence: log L212 "..."
   R2  change: input 1 frame   result: FAIL  evidence: frame_0001.png magenta
   R3  change: remap off       result: PASS  evidence: frame_0001.png ok
## Root cause   mechanism, in one sentence
## Fix          diff / commit, backup path
## Proof        real-artifact evidence after fix
## Lesson       copied to MEMORY.md
```

## 2. Making a cheap reproduction
- **Shrink time:** 1 frame instead of 300, a 1-row CSV, one endpoint, one test (`pytest -k name`, `vitest -t name`).
- **Shrink the environment:** a clean shell (`env -i bash --noprofile --norc`), a fresh container (`docker run --rm -it image sh`), `--factory-startup` for Blender, a fresh browser profile.
- **Keep the failing input:** copy it into `debug/fixtures/` before you change anything.
- **Never** debug against the only copy of production data. Copy it first.

## 3. Look at the output, not the theory
| Output type | How to look |
|---|---|
| Logs | Find the **first** error: `grep -n -m1 -iE 'error|fatal|exception|traceback' log`. Then read 30 lines above it. |
| Long logs | `awk 'NR>=a && NR<=b'` around timestamps. Correlate by request ID or trace ID. |
| Images or frames | Open the first, middle and last frames. Make a contact sheet (`ffmpeg -i f_%04d.png -vf "select=not(mod(n\,30)),scale=320:-1,tile=6x4" sheet.png`). Check file sizes for outliers (`ls -lS`). |
| Web pages | Take a screenshot, check the console errors, look at the network tab for 4xx/5xx and blocked responses, and run `curl -sI` for headers. |
| Data | Compare row counts, checksums (`shasum -a 256`), and `diff <(sort a) <(sort b)`. |
| Processes | Exit code (`echo $?`, `$LASTEXITCODE`), stderr kept apart from stdout, `strace`/`dtruss` for file and permission problems. |

## 4. Hypotheses
- Write each hypothesis so it can be **falsified**: "If the cache is stale, clearing it makes the error vanish and recreating the stale entry brings it back."
- Rank them by (likelihood × cheapness to test). Test the cheap ones first.
- Differential debugging: find a configuration that works and one that doesn't, then move the differences across one by one.
- Rubber duck the chain out loud. A gap in the chain is where the bug hides.

## 5. Bisecting
```bash
git bisect start <bad> <good>
git bisect run ./debug/test.sh   # 0 = good, 1-127 (not 125) = bad, 125 = skip
git bisect reset
```
In `test.sh`, build first and return 125 when the build fails: `make || exit 125`.

When there is no git: bisect the numbered backups (`file.001`…`file.017`), the config files (comment out half), the dependencies (pin half to their old versions), or the data (split it in half).

## 6. Intermittent and flaky bugs
- Measure the failure rate first: `for i in $(seq 50); do ./repro.sh >/dev/null 2>&1 || echo FAIL; done | wc -l`.
- Usual causes are races (ordering, async without an await), time (time zones, DST, timeouts), shared state (test order, global caches), resource limits (file descriptors, memory, disk full, rate limits), and network (DNS, TLS, retries).
- Randomise the test order (`pytest -p random_order`, `vitest --sequence.shuffle`) to expose shared state.
- To claim a fix, run at least as many consecutive passes as the number of runs that previously produced 3 failures. A practical floor is 20.

## 7. Root cause and where to fix it
- Keep asking "why" until you reach something you control: code, config, an environment default, or a missing check.
- Fix it at the **lowest layer you own** that removes the cause for every caller.
- **Anti-patterns:** `|| true`, a bare `except: pass`, retry-until-green, raising timeouts without knowing why, `--force` flags, and disabling the test.
- If the cause is upstream (a vendor or the OS), apply a documented workaround and link the upstream issue in MEMORY.md.

## 8. Safety rules during debugging
- Make a numbered backup before every edit (`scripts/numbered_backup.sh`). For many files, use a git commit or a tarball with a checksum.
- Destructive steps (delete, migrate, prune, force-push) only run after a clean verify, and only with the user's OK.
- Never "fix" a bug by weakening security: no `chmod 777`, no disabled TLS verification, no machine-wide `Unrestricted` execution policy.

## 9. Real cases (anonymised)
1. **Magenta render frames.** Retiming an animation with a time-remap also remapped the image-sequence texture lookups, so they pointed at frames that didn't exist and rendered as the "missing texture" colour.
   - Evidence: opening the frames.
   - Fix: scale the keyframes and their handles instead of remapping time.
   - Lesson: retime with keyframes, never with a global remap, when image sequences are used.
2. **A false-failure verify.** A copy-and-verify script counted rsync's "skipping non-regular file" notices for symlinks as differences.
   - Fix: filter those exact lines and keep every other difference fatal.
   - Data stayed safe because deletion was gated on a clean verify.
3. **The Windows SSH PATH.** A tool wrapper worked in an interactive desktop session but not over OpenSSH, because the SSH session didn't pick up the **User** PATH entry.
   - Fix: move the wrapper's folder to the **Machine** PATH and restart `sshd`.
4. **PowerShell execution policy over SSH.** A `.ps1` wrapper was blocked by the execution policy.
   - Fix: call the underlying `.exe` directly. The policy only governs scripts.
5. **DISM `0x8000ffff`.** Enabling a Windows feature failed with "catastrophic failure" while a reboot was pending.
   - Fix: reboot, then retry.
   - Lesson: check for a pending reboot before any servicing command.
6. **zsh argument passing.** `opts="--a 1 --b 2"; cmd $opts` passed one argument, because zsh doesn't word-split unquoted variables.
   - Fix: use an array and `"${opts[@]}"`.
