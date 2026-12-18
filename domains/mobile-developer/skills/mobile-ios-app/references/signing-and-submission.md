# iOS signing and submission

## Current Apple requirements (verified 2026-12-18)

- Since 28 Apr 2026: uploads must be built with Xcode 26+ against the iOS/iPadOS 26 SDK. This is about the build SDK only; your minimum deployment target can stay lower.
- iOS 27 / Xcode 27 shipped Sept 2026; Apple announced that from April 2027 uploads need the iOS 27 SDK (exact day not confirmed at time of writing).
- Release notes reports: apps built with the iOS 27 SDK must configure a launch screen in Info.plist.
- Privacy manifests: since 1 May 2024 App Store Connect rejects uploads that don't declare required-reason API use. Listed third-party SDKs must include a manifest and signature.
- Age ratings: new 13+, 16+, 18+ tiers (12+ and 17+ removed); the updated questionnaire had to be answered by 31 Jan 2026 to keep submitting updates.

## Signing pieces

| Piece | Purpose |
|---|---|
| Apple Developer Program membership (individual or organisation) | Required to distribute |
| Bundle ID (App ID) + capabilities | Push, Sign in with Apple, iCloud, App Groups… |
| Apple Distribution certificate | Signs App Store/TestFlight builds |
| App Store provisioning profile | Ties cert + App ID |
| App Store Connect API key (`.p8`, key ID, issuer ID) | CI uploads and automatic provisioning |
| APNs auth key (`.p8`) | Server-side push (separate from the API key) |

Prefer automatic signing. In CI:

```bash
xcodebuild archive -scheme App -configuration Release \
  -archivePath build/App.xcarchive -allowProvisioningUpdates \
  -authenticationKeyPath "$ASC_KEY_PATH" -authenticationKeyID "$ASC_KEY_ID" \
  -authenticationKeyIssuerID "$ASC_ISSUER_ID"
```

`ExportOptions.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>method</key><string>app-store-connect</string>
  <key>destination</key><string>upload</string>
  <key>signingStyle</key><string>automatic</string>
</dict></plist>
```

With `destination=upload`, `-exportArchive` uploads directly to App Store Connect.

## Version numbers

- `CFBundleShortVersionString` (marketing, `1.4.0`) and `CFBundleVersion` (build, must increase per upload for that version). Use the CI build number for `CFBundleVersion`.

## Privacy manifest template (adapt; remove what you don't use)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>NSPrivacyTracking</key><false/>
  <key>NSPrivacyTrackingDomains</key><array/>
  <key>NSPrivacyCollectedDataTypes</key><array>
    <dict>
      <key>NSPrivacyCollectedDataType</key><string>NSPrivacyCollectedDataTypeEmailAddress</string>
      <key>NSPrivacyCollectedDataTypeLinked</key><true/>
      <key>NSPrivacyCollectedDataTypeTracking</key><false/>
      <key>NSPrivacyCollectedDataTypePurposes</key><array>
        <string>NSPrivacyCollectedDataTypePurposeAppFunctionality</string>
      </array>
    </dict>
  </array>
  <key>NSPrivacyAccessedAPITypes</key><array>
    <dict>
      <key>NSPrivacyAccessedAPIType</key><string>NSPrivacyAccessedAPICategoryUserDefaults</string>
      <key>NSPrivacyAccessedAPITypeReasons</key><array><string>CA92.1</string></array>
    </dict>
  </array>
</dict></plist>
```

Pick reason codes from Apple's "Describing use of required reason API" page; don't guess them.

## TestFlight

- Internal testers (team members) get builds after processing; external testers need a short Beta App Review for the first build of a version.
- Fill "What to Test"; add the demo account in Test Information.

## Pre-submission checklist

- [ ] Correct Xcode/SDK; build number increased
- [ ] Privacy manifest + nutrition label consistent
- [ ] Demo account and notes in App Review Information
- [ ] Account deletion in-app; Sign in with Apple if social login offered
- [ ] IAP products created, in "Ready to Submit", attached to the version
- [ ] Age rating questionnaire answered (new tiers)
- [ ] Screenshots for 6.9" iPhone (and 13" iPad if iPad supported)
- [ ] User approved the TestFlight build before "Submit for Review"
