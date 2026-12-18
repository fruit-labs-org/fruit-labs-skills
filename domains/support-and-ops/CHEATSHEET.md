# Support and ops cheatsheet

## Domain and email
- Registrar, DNS host and mail host are three roles; know where each lives.
- SPF one record only; DKIM per sender; DMARC start `p=none`, read reports, then tighten.
- Bulk senders need aligned auth and one-click unsubscribe (Gmail, Yahoo rules).
- Lower TTL before a change; keep old records until the new ones verify.
- Audit with the read-only mail DNS script before and after.

## Maintenance retainer
- Tiers by hours and response time, written down; monthly checklist with evidence.
- Backups: test a restore, not just the backup job.
- Update in staging first; log every change; client report is a bulleted summary.
- Incident: acknowledge, contain, fix, review; keep a timeline.

## App store publishing
- Check the current SDK/target floors before building.
- Privacy forms and data-safety answers must match the app's real behaviour.
- Account deletion in-app if accounts exist.
- Use testing tracks and staged rollout; keep review notes and test login ready.

## Two-machine workstation
- Key-only SSH; no passwords; confirm before restart or destructive commands.
- Docker on the GPU box via a Docker context; prove GPU use with utilisation logs.
- Shared folder and tunnels documented in the project memory.

## Safe cleanup
- Report first (read-only), then clean official caches with the tool's own command.
- Explicit path list only; refuse symlinks and protected folders.
- Copy, SHA-256 verify, count, then delete with confirmation.
- Never touch Downloads or user documents unasked.

## Always
- Report deploys and changes as bullets: what, where, version, what remains.
- No secrets in notes; name the env var.
