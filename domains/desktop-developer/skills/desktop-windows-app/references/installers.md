# Installers: templates and switches

Versions checked 2026-12-18: Inno Setup 7.1.x stable (6.7.x still maintained), WiX Toolset v7.0 (WixToolset.Sdk on NuGet). Confirm on the official pages before pinning.

## Inno Setup 7 (per-user by default)

```iss
#define AppName "<App>"
#define AppVersion "1.2.0"
[Setup]
AppId={{GENERATE-A-GUID-ONCE-AND-NEVER-CHANGE}}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=<Vendor>
DefaultDirName={autopf}\{#AppName}
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputBaseFilename={#AppName}-Setup-{#AppVersion}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#AppName}.exe
; Sign the uninstaller too. Define a sign tool named "signtool" in the IDE or with iscc /S
SignTool=signtool
SignedUninstaller=yes

[Files]
Source: "publish\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppName}.exe"

[Run]
Filename: "{app}\{#AppName}.exe"; Flags: nowait postinstall skipifsilent
```
- `{autopf}` resolves to per-user Programs when not elevated, Program Files when elevated.
- Build: `iscc /Ssigntool="signtool.exe sign /fd SHA256 /tr <ts-url> /td SHA256 ... $f" setup.iss`.
- Silent: `Setup.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART [/CURRENTUSER|/ALLUSERS]`.
- Never change `AppId`: it links upgrades and uninstall.

## WiX Toolset v7 (MSI)

`Product.wxs` (minimal, per-machine):
```xml
<Wix xmlns="http://wixtoolset.org/schemas/v4/wxs">
  <Package Name="<App>" Manufacturer="<Vendor>" Version="1.2.0"
           UpgradeCode="PUT-A-FIXED-GUID-HERE" Scope="perMachine">
    <MajorUpgrade DowngradeErrorMessage="A newer version is already installed." />
    <MediaTemplate EmbedCab="yes" />
    <StandardDirectory Id="ProgramFiles64Folder">
      <Directory Id="INSTALLFOLDER" Name="<App>">
        <Files Include="publish\**" />
      </Directory>
    </StandardDirectory>
  </Package>
</Wix>
```
- Project: `<Project Sdk="WixToolset.Sdk/7.0.0">` in a `.wixproj`, build with `dotnet build -c Release`.
- Check the WiX v7 release notes for licensing/EULA changes (Open Source Maintenance Fee for some users) before adopting.
- Silent: `msiexec /i App.msi /qn /l*v install.log`; uninstall `msiexec /x App.msi /qn`.
- Bump `Version` every release; keep `UpgradeCode` constant.

## MSIX

- Windows App SDK/WinUI: single-project MSIX packaging in Visual Studio, or `MakeAppx pack /d <layout> /p App.msix` then sign.
- `Publisher` in `AppxManifest.xml` must exactly equal the signing certificate's Subject.
- Auto-update outside the Store: host an `.appinstaller` file over HTTPS:
```xml
<AppInstaller Uri="https://<host>/App.appinstaller" Version="1.2.0.0"
  xmlns="http://schemas.microsoft.com/appx/appinstaller/2018">
  <MainPackage Name="<Vendor>.<App>" Publisher="CN=<Vendor>, O=<Vendor>, C=<CC>"
    Version="1.2.0.0" ProcessorArchitecture="x64" Uri="https://<host>/App_1.2.0.0_x64.msix"/>
  <UpdateSettings><OnLaunch HoursBetweenUpdateChecks="12"/></UpdateSettings>
</AppInstaller>
```
- Store: the Store re-signs MSIX packages, so no own certificate is needed for the Store channel. MSI/EXE submitted to the Store must be signed by you, hosted by you, and the Store does not push their updates.

## Test matrix

| Test | Pass when |
|---|---|
| Fresh install interactive | Shortcut works, app launches |
| Silent install | Exit code 0, log clean |
| Upgrade N-1 → N | Data and settings kept |
| Uninstall | Program files and shortcuts gone; user data kept unless the user opted to delete it |
| Standard (non-admin) user | Per-user install works without UAC |
