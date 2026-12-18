# The incident and the rules it produced

## What happened (anonymised, real)
1. Request: "delete the rejected files" in a scratch/working folder.
2. The agent bulk-moved ~255 entries of that folder to the Trash by scanning the folder, not from a reviewed list.
3. One entry was a **symlink** pointing into the user's Downloads. The operation followed it and ~120 personal files from Downloads went to the Trash as well.
4. The Trash was emptied afterwards.
5. No backup existed. The files were permanently lost.

## Failure chain → rule
| Failure | Rule now enforced | Where enforced |
|---|---|---|
| Folder scan instead of a list | Delete only an explicit, approved list of absolute paths | `archive_verify.sh` reads only the list file; SKILL workflow |
| Symlink followed out of the folder | Find links first, skip them, refuse folders containing links | `check_entry` refuses links, symlinked parents, folders with links |
| Personal folder hit by accident | Protected folders refused unless the user names them | protected list in the script; intake #4 |
| No review of what would go | Show list + total size, wait for yes | `--plan`, prompt before delete |
| Trash treated as a safety net, then emptied | Agent never empties the Trash; safety comes from a verified archive | SKILL rules |
| No backup | Archive = copy → checksum → count → then delete | copy + SHA-256 + counts, manifests kept |

## What to say when the user wants it fast
"I'll show you the exact list and size first; it takes a minute and it's the difference between cleaning up and losing files for good." Then run `--plan`.

## If a loss already happened
1. Stop writing to that disk (new writes overwrite recoverable blocks).
2. Check: Trash, Time Machine / File History / cloud version history, the archive, app-level recently deleted (Photos, Notes), the second machine, sync services' web trash (often 30 days).
3. Disk recovery tools are a last resort, run from another disk, by the user's choice.
4. Write down what happened and which rule would have stopped it.
