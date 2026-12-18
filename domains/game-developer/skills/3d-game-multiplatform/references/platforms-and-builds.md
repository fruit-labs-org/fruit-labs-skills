# Platform specifics and build automation

## Per-platform checklist
| Platform | Must handle |
|---|---|
| Windows | D3D12/Vulkan/D3D11 choice, fullscreen modes, alt-tab, Authenticode signing |
| macOS | Metal, universal binary, Retina scale, notch safe area in fullscreen, hardened runtime + notarization |
| Linux | Vulkan (or GL), XDG paths, Steam Linux Runtime or Proton, controller hotplug |
| Android | AAB, target API 36, Vulkan with GLES fallback, ASTC/ETC2, safe areas, back button = pause/menu, app pause/resume, 64-bit |
| iOS | Xcode 26 SDK, Metal, ASTC, safe areas/home indicator, pause on background, privacy manifest |

Use engine path APIs (`Application.persistentDataPath`, Godot `user://`, Unreal `FPaths::ProjectSavedDir()`), never hard-coded paths.

## CI build matrix (concept)
- Runners: Windows (Windows builds), Linux (Linux + Android builds), macOS (macOS + iOS builds; also Android if needed).
- Cache engine/library folders (Unity `Library/`, Unreal DDC) between runs; they dominate build time.
- Secrets as CI variables: `ANDROID_KEYSTORE_B64`, `ANDROID_KEYSTORE_PASS`, `APPLE_TEAM_ID`, `APP_STORE_CONNECT_API_KEY`, `APPLE_NOTARY_PROFILE`. Never commit them.
- Artefacts: `<game>-<platform>-<version>-<shortsha>.<ext>` plus a build report.

## Headless build commands
- **Unity:** `Unity -batchmode -nographics -quit -projectPath . -buildTarget <Win64|OSXUniversal|Linux64|Android|iOS> -executeMethod Build.Run -logFile -` where `Build.Run` is your static C# method calling `BuildPipeline.BuildPlayer` (Unity 6 also offers Build Profiles; select the profile in your method). Unity licence activation on CI is required (check Unity's current CI licensing docs).
- **Godot:** `godot --headless --export-release "<Preset Name>" build/<file>` with presets in `export_presets.cfg` and matching export templates installed for the exact engine version. iOS export produces an Xcode project that you then build/sign with `xcodebuild`.
- **Unreal:** `RunUAT.bat BuildCookRun -project=<abs>.uproject -platform=<Win64|Mac|Linux|Android|IOS> -clientconfig=Shipping -build -cook -stage -pak -archive -archivedirectory=<out>` (Linux target from Windows needs the cross-compile toolchain; iOS/Mac need a Mac).
- **iOS (all engines):** `xcodebuild -workspace/-project ... -scheme ... -configuration Release archive`, then `-exportArchive` with an `ExportOptions.plist`, upload via App Store Connect API or Transporter.

## Smoke test per build
Launch → reach first level → 60 s scripted or manual play → quit, with a log line per step; fail CI if the log lacks the "level loaded" marker (desktop builds can run headless/offscreen; mobile via device farm or manual).
