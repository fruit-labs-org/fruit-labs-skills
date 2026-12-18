# VPS baseline (Ubuntu/Debian LTS)

Take a provider snapshot before you start, and again before any risky change.

## First hour
1. Update: `sudo apt-get update && sudo apt-get -y full-upgrade`, then reboot if the kernel changed.
2. Create a non-root sudo user, add your **public** key, and test login in a **second** session before you change sshd.
3. SSH hardening in `/etc/ssh/sshd_config.d/10-hardening.conf`:
   ```
   PermitRootLogin no
   PasswordAuthentication no
   KbdInteractiveAuthentication no
   ```
   Check with `sudo sshd -t`, then `sudo systemctl reload ssh`. Keep the old session open until a new login works.
4. Firewall, default deny inbound:
   - `sudo ufw default deny incoming && sudo ufw allow OpenSSH && sudo ufw allow 80,443/tcp && sudo ufw enable`
   - Better still, restrict SSH to a VPN or mesh address range and use the provider's cloud firewall as a second layer.
5. Automatic security updates: `sudo apt-get install -y unattended-upgrades` then `sudo dpkg-reconfigure -plow unattended-upgrades`.
6. Brute-force noise: if SSH must face the internet, use key-only auth plus fail2ban or the provider firewall.
7. Time and logs: check `timedatectl` (NTP on), and cap the journald size (`SystemMaxUse=`).

## Docker on a VPS
- Install from Docker's official apt repository (docs.docker.com/engine/install/ubuntu). Don't mix it with the distro's `docker.io`.
- **Published ports bypass ufw.** Docker writes its own iptables rules. Bind internal services to localhost (`127.0.0.1:5432:5432`) or keep them on an internal network with no `ports:`. Verify with `ss -tlnp` and an external `nmap -Pn <ip>` that you are authorised to run.
- The `docker` group is root-equivalent. Only admins belong in it.
- Set log rotation in `/etc/docker/daemon.json` (`max-size`, `max-file`).
- Use `restart: unless-stopped` and health checks in compose.

## Reverse proxy and TLS
- Caddy (automatic HTTPS by default) or Traefik (Coolify's default proxy) in front. Only ports 80 and 443 are public.
- Set HSTS and the security headers at the proxy (see the `web-speed-security-fix` skill).

## Backups and monitoring
- Database: a nightly dump (`pg_dump -Fc`) to S3-compatible off-site storage with versioning or object lock. Test a restore monthly.
- Volumes and config: back them up too. Provider snapshots are a complement, not a replacement (same vendor, same account).
- External uptime check, disk-usage alert at 80%, and certificate expiry alert (see `monitoring-incident-response`).
