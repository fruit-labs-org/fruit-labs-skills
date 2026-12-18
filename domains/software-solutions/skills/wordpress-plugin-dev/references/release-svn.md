# Releasing on WordPress.org (SVN)

## First submission
1. Zip passes Plugin Check (Plugin repo category) and the readme validator.
2. Submit at wordpress.org/plugins/developers/add/ while logged in. The slug comes from the Plugin Name in the main file; it can't be changed after approval, so get it right.
3. Answer reviewer emails by fixing **all** listed issues (they are examples, not the full list) and re-uploading via the same page.

## SVN layout
```
/assets/     banner-772x250.png, banner-1544x500.png, icon-128x128.png, icon-256x256.png, screenshot-1.png …
/trunk/      latest code (development head)
/tags/1.0.0/ frozen release copies
```

## Release commands
```bash
svn co https://plugins.svn.wordpress.org/<slug> <slug>-svn
cd <slug>-svn
rsync -a --delete --exclude-from=../.distignore ../<slug>/ trunk/   # review the diff before commit
svn add --force trunk assets
svn status | grep '^!' | awk '{print $2}' | xargs -r svn rm          # removed files; review the list first
svn cp trunk tags/1.2.0
svn ci -m "Release 1.2.0" --username <wporg-user>
```
- Bump `Version:` in the main file **and** `Stable tag:` in readme.txt to the same number before copying to the tag.
- Do not use SVN as a development repo: commit only releases.
- Asset MIME: set `svn propset svn:mime-type image/png assets/*.png` if images download instead of display.
- The listing updates within minutes; zips are rebuilt from the tag.

## GitHub alternative
The `10up/action-wordpress-plugin-deploy` GitHub Action deploys a tag to SVN using `SVN_USERNAME` / `SVN_PASSWORD` secrets. Review the action version before use.

## Update checklist
- [ ] Changelog entry
- [ ] DB migrations run on `plugins_loaded` version check (activation hook does not fire on update)
- [ ] `Tested up to` set to the current WP major
- [ ] Upgrade tested from the previous tag with real data
