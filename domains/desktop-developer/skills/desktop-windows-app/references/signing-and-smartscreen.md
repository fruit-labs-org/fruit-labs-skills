# Code signing and SmartScreen (Windows)

## Facts that drive the decision (checked 2026-12-18)

- **Validity cap:** publicly trusted code-signing certificates (OV and EV) issued on/after 1 March 2026 are limited to **460 days** (CA/B Forum ballot CSC-31). Some CAs issue 458–459 days to stay under the cap. Existing certs keep their original expiry.
- **Private keys must be on hardware** (FIPS 140-2 L2+/CC EAL4+ token or cloud HSM) for public code-signing certificates since 2023. No more `.pfx` on a build server.
- **Azure Artifact Signing** (formerly Trusted Signing) is **generally available since January 2026**, initially in the USA, Canada and Europe. Microsoft-managed short-lived certificates, identity validation per organization (and individuals where offered), integrates with `signtool` via a dlib.
- **SmartScreen is reputation-based.** EV certificates no longer give instant reputation. Signing proves identity; reputation still builds with downloads over time. Users have reported warnings even with Artifact Signing, so plan for it.
- **Smart App Control** (Windows 11) blocks unsigned or untrusted code; sign every binary, not only the installer.

## Choose a signing method

| Method | Use when | Notes |
|---|---|---|
| Azure Artifact Signing | Org or eligible individual in a supported region; CI builds | No hardware to manage; certificates rotate automatically; timestamp mandatory |
| OV cert on cloud HSM (CA's cloud signing service) | Not eligible for Artifact Signing; CI builds | Sign via CA's tool or KSP |
| OV/EV on USB token | Low volume, manual releases | Token must be plugged into the signing machine; awkward for CI |
| Store-only MSIX | Only shipping through the Microsoft Store | Store re-signs the package |

## Artifact Signing with signtool

1. In Azure: create an Artifact Signing account, complete identity validation, create a certificate profile (Public Trust), assign the "Artifact Signing Certificate Profile Signer" role (name may still read "Trusted Signing…" in some UIs) to the CI identity.
2. Install the Artifact Signing client tools (dlib) on the build agent from Microsoft's official package.
3. `metadata.json`:
```json
{ "Endpoint": "https://<region>.codesigning.azure.net",
  "CodeSigningAccountName": "<account>",
  "CertificateProfileName": "<profile>" }
```
4. Sign:
```powershell
signtool sign /v /fd SHA256 /tr "http://timestamp.acs.microsoft.com" /td SHA256 `
  /dlib "<path-to>\Azure.CodeSigning.Dlib.dll" /dmdf metadata.json .\publish\App.exe
```
5. Auth via env vars for `DefaultAzureCredential`: `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET` (or OIDC federated credentials in GitHub Actions; preferred, no long-lived secret).

Confirm the endpoint, timestamp URL and dlib package name against Microsoft Learn at the time of setup; they are the parts most likely to change.

## Token/HSM cert with signtool

```powershell
signtool sign /fd SHA256 /tr <CA-timestamp-url> /td SHA256 /sha1 <CERT_THUMBPRINT> .\App.exe
```

## Verify

```powershell
signtool verify /pa /v .\App.exe
Get-AuthenticodeSignature .\App.exe
```
Status must be `Valid`, with a timestamp countersignature.

## When SmartScreen still warns

- Check that every file is signed with the same publisher identity.
- Keep the same certificate subject across releases; reputation follows the publisher identity and file hashes.
- Submit the file to Microsoft's malware analysis portal as a software developer if it's flagged.
- Tell users what the dialog looks like and which publisher name to expect. Never tell them to turn SmartScreen off.
