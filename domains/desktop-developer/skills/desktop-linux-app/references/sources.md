# Sources (checked 2026-12-18)

- Ubuntu 26.04 LTS released 23 April 2026: https://canonical.com/blog/2026/04/23/canonical-releases-ubuntu-26-04-lts-resolute-raccoon
- Ubuntu 26.04 release notes: https://documentation.ubuntu.com/release-notes/26.04/
- Ubuntu 26.04.1 (upgrades opened for 24.04 users): https://www.ghacks.net/2026/08/29/canonical-releases-ubuntu-26-04-1-lts-opening-upgrades-for-noble-numbat-users/
- Fedora 45 released 3 November 2026: https://phoronix.com/news/Fedora-45-Released
- Flathub runtimes: https://docs.flathub.org/docs/for-app-authors/runtimes
- Flatpak available runtimes: https://docs.flatpak.org/en/latest/available-runtimes.html
- Freedesktop SDK 25.08 announcement: https://discourse.flathub.org/t/freedesktop-sdk-25-08-0-released/10399
- Freedesktop SDK 26.08 released: https://phoronix.com/news/FreeDesktop-SDK-26.08
- GNOME 51 SDK on Freedesktop 26.08: https://thisweek.gnome.org/posts/2026/08/twig-263/
- KDE 6.10 Flatpak runtime: https://discuss.kde.org/t/flatpak-org-kde-sdk-6-10-runtime-is-now-available/41158
- AppImage best practices (build on oldest target): https://docs.appimage.org/reference/best-practices.html
- AppImage FUSE wiki (libfuse2t64 on 24.04): https://github.com/AppImage/AppImageKit/wiki/FUSE
- Tauri AppImage guide: https://v2.tauri.app/distribute/appimage/
- Desktop Entry spec: https://specifications.freedesktop.org/desktop-entry-spec/latest/
- AppStream metainfo: https://www.freedesktop.org/software/appstream/docs/
- XDG Base Directory spec: https://specifications.freedesktop.org/basedir-spec/latest/
- GitHub arm64 runners (ubuntu-24.04-arm): https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- Debian wiki, third-party repos and signed-by: https://wiki.debian.org/DebianRepository/UseThirdParty

Not verified / check before relying on it:
- Whether the stable GNOME 51 runtime is published on Flathub at the time of reading (beta SDK confirmed).
- glibc versions of Ubuntu 26.04 and Fedora 45 (not stated in this skill; read them with `ldd --version` in a container).
- Whether newer AppImage runtimes remove the FUSE 2 requirement for your tool chain.
