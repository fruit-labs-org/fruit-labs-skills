# Changelog

## 1.1.0 (2026-12-29)
Eight new skills, 171 in total:
- `3d-cloud-gpu-render`, `3d-human-motion`
- `web-admin-panel`, `web-page-quality-standard`, `ai-in-app-assistant`
- `motion-cartoon-reel`, `video-retail-footage-reel`, `social-release-everywhere`

## 1.0.1 (2026-12-23)
- Replaced eight dead source links in eight skills: `web-hosting-deploy`, `docker-remote-wsl2`, `graphic-design-render-toolchain`, `billing-pos-software`, `safe-storage-cleanup`, `mobile-android-app`, `mobile-cross-platform-app` and `social-analytics-report`.
- `billing-pos-software`: the Malaysia e-Invoice phases now follow the official LHDN timeline, including phase 4 (up to MYR 5 million, from 1 January 2026) and the exemption below MYR 3 million.
- `social-analytics-report`: softer wording on how a Views-based engagement rate compares with the old one, to match its source.

## Website 2026-12-23
- Skill files and `llms.txt` now open with the right characters (dashes, arrows and symbols were garbled in the browser).
- The installer ignores a version that isn't `main` or a release tag, so a crafted link can no longer put extra commands into the text you copy.
- Copy buttons go back to "Copy" after a double click.
- In the installer, "Clear" now survives a reload, the plugin and zip boxes say when nothing is picked, and clearing the filter closes the lists it opened.
- Every cheatsheet prints on one A4 page. Most came out as two.
- Folder names and commands in tables no longer break in the middle of a word on phones.
- Long links on about 150 reference pages no longer run off the screen on phones.
- Windows paths and code keep their backslashes, and a paragraph after a list is no longer glued to the last item.
- Wide code and tables can be scrolled with the keyboard.
- Easier to read badges on the coloured page heads, and a cleaner heading order for screen readers.
- Domain pages no longer show the same introduction twice.
- Links to the site now show a preview image when shared.
- Visitor statistics (Cloudflare) are no longer blocked by the site's own security policy.
- Added `/changelog.json`, the changelog in a machine-readable form.

## 1.0.0 (2026-12-18)
- First public release: 24 domains, the `fruit-labs` router skill, project templates, printable cheat sheets, install prompts for every major AI agent, a Claude Code plugin marketplace, `llms.txt` and `skills.json`.
