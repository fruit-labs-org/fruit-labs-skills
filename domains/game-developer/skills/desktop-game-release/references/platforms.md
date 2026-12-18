# Per-OS builds, saves and signing

## Save and config locations
| OS | Saves / config | Notes |
|---|---|---|
| Windows | `%APPDATA%\<Studio>\<Game>\` (Roaming) or `%USERPROFILE%\Saved Games\<Game>\` | Never the install folder. Use `SHGetKnownFolderPath` (`FOLDERID_RoamingAppData` / `FOLDERID_SavedGames`). |
| macOS | `~/Library/Application Support/<bundle-id or Game>/` | Caches in `~/Library/Caches/`. Engines expose this (Unity `persistentDataPath`, Godot `user://`). |
| Linux | `$XDG_DATA_HOME/<game>/` (default `~/.local/share/<game>/`), config in `$XDG_CONFIG_HOME` (default `~/.config/<game>/`) | Respect the env vars when set. |

Atomic save: write `save.tmp`, flush/fsync, rename over `save.dat`; keep `save.bak`. Version the format and migrate old saves.

## Windows
- x64 build; test on Windows 10 and 11 if you claim both.
- Sign every shipped exe/dll: `signtool sign /fd SHA256 /tr <timestamp-url> /td SHA256 /f ...` or Artifact Signing (Azure) integration. Verify: `signtool verify /pa /v Game.exe`.
- SmartScreen: EV certificates lost instant trust in 2024; all new files build reputation. Microsoft Artifact Signing (formerly Trusted Signing) is GA; eligibility limited by country and org/individual status (check current docs).
- Ship prerequisites (VC++ runtime, DirectX legacy redist only if needed) via Steam's redistributable install scripts, not a custom installer.

## macOS
- Universal binary (arm64 + x86_64) unless you drop Intel deliberately.
- Hardened runtime + secure timestamp are required for notarization.
- Sign inside-out: frameworks, dylibs, plugins, helper executables, then the app. Avoid relying on `--deep` for signing.
- Entitlements: start with none. Add only what fails without them (e.g. `com.apple.security.cs.disable-library-validation` for unsigned third-party plugins; JIT-related ones only for engines that need them, such as Mono). Extra exceptions can cause Gatekeeper rejection even after notarization succeeded.
- `xcrun notarytool store-credentials <profile>` once (credentials stay in the keychain; never in the repo), then `notarytool submit --wait`, `notarytool log <id>` on failure, `stapler staple`, `stapler validate`, `spctl -a -vvv -t install`.
- `altool` is deprecated for notarization: use `notarytool`.
- Retina: render at backing scale; test fullscreen on notched MacBooks (safe area).

## Linux
- Two choices: native build against the Steam Linux Runtime, or Windows build under Proton.
- Proton blockers: some anti-cheat middleware, some media codecs, missing Windows features. Valve marks these Unsupported.
- If native: x86_64, Vulkan or OpenGL, test on SteamOS (Deck) and one desktop distro; ship only libraries the runtime lacks; respect XDG paths.
- Controller hotplug and Steam Input behave the same as Windows when Steam is the launcher.

## Clean-machine smoke test (each OS)
Fresh user account or VM, no SDKs installed → install from store/zip → launch → controller-only playthrough of the first 10 minutes → change settings, quit, relaunch (settings kept) → save, quit, reload.
