# Storage and housekeeping

4K films are heavy. A 108 s film produced:
- 84 GB of 16-bit frames
- 7 GB of project files
- 4 GB of master

## After delivery
1. **Delete only from an explicit, approved list of paths.** Check every path with `[ -L path ]` and skip symlinks. Never sweep user folders such as Downloads, Documents or Desktop.
2. **Safe to delete:**
   - rejected music candidates and their stems
   - `node_modules`
   - 4K test stills
   - `.blend1` backups
   - speed variants (they can be re-made from the master)
3. **Archive finished projects to the farm share:** `scripts/archive_verify.sh`.
   - It copies with `rsync --no-links --exclude node_modules`.
   - It verifies with `rsync -c -n -i`. Ignore the "skipping non-regular file" lines, which are symlinks, not differences.
   - It compares file counts, and only then deletes the local copy.
4. Keep the rendered frames on the share until any re-edit is finished. Re-edits need no re-render.

## Docker and other heavy tools
- Run Docker on the GPU/storage box (WSL2 Ubuntu + `docker.io`) and point the laptop's CLI at it with `docker context create box --docker host=ssh://box`.
- On Windows, SSH sessions only see the **Machine** PATH. Put a `docker.cmd` wrapper (`wsl -d Ubuntu -u root -- docker %*`) in a folder on the Machine PATH, then restart sshd.
- Set `vmIdleTimeout=-1` and `instanceIdleTimeout=-1` in `.wslconfig` so containers keep running.
