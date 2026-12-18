# KiCad projects in git

## Commit
- `*.kicad_pro`, `*.kicad_sch` (all sheets), `*.kicad_pcb`, `fp-lib-table`, `sym-lib-table`, `*.kicad_dru` (custom rules), `*.kicad_jobset`.
- Project-local libraries: `<project>.kicad_sym`, `<project>.pretty/`, `3dmodels/` (referenced with `${KIPRJMOD}`).
- Docs: `requirements.md`, `power-budget.md`, `bringup-log.md`, `CHANGES-revX.md`, `sim/*.cir`.
- Release outputs per revision under `fab/revA/…` **or** as release artefacts (CI). Never overwrite an ordered revision's outputs.

## Ignore (`.gitignore`, based on the GitHub KiCad template)
```gitignore
# KiCad temporary and backup files
*.000
*.bak
*.bck
*.kicad_pcb-bak
*.kicad_sch-bak
*-backups/
*-bak
*~
~*
_autosave-*
\#auto_saved_files\#
*.tmp
*-save.pro
*-save.kicad_pcb
fp-info-cache
~*.lck
# Local git-based history (KiCad 9+) and per-user view settings
.history
*.kicad_prl
# Autorouter exchange
*.dsn
*.ses
# Generated outputs at the top level (re-generate from source)
*.net
# Only ignore stray CSV/XML exports at the repo root (fab/ outputs stay tracked):
/*.csv
/*.xml
```
Note: the upstream template ignores **all** `*.csv` and `*.xml`, which would silently drop committed BOMs; the version above only ignores them at the repo root.

## Conventions
- Revision letter in title block and silkscreen via a text variable (`${REVISION}`), board name + rev + date on silk.
- Tags: `revA-ordered` when outputs are sent, `revA-verified` after testing. Branch per revision (`rev-b`), not per feature — KiCad files merge poorly; one editor per board file at a time.
- Commit messages say what changed electrically ("R12 10k→4k7: I2C rise time"), so the history doubles as a change log.
- Diffing: `kicad-cli sch export pdf` / `pcb export pdf` for both revisions and compare visually; community visual-diff tools exist — review any before installing.
- CI (optional): run `kicad-cli sch erc --exit-code-violations` and `kicad-cli pcb drc --exit-code-violations` on every push, and `jobset run` to build outputs on tags.
