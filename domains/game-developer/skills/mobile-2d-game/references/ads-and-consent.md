# Ads and consent

## Order of operations at launch
1. Load local settings.
2. Request consent info update (UMP or your certified CMP). In EEA/UK/CH show the form if required.
3. iOS only, and only if you track (IDFA, cross-app attribution beyond SKAdNetwork/AdAttributionKit): call `ATTrackingManager.requestTrackingAuthorization` after the app is active, with `NSUserTrackingUsageDescription` set. A pre-prompt screen explaining why is allowed; incentivising "Allow" is not.
4. Initialise the ads SDK, then preload one rewarded and one interstitial.
5. Settings screen: "Privacy options" button that reopens the CMP form.

## Consent facts (Google)
- Since 16 Jan 2024 a Google-certified CMP integrated with IAB TCF is required to serve personalised ads in the EEA and UK; Switzerland since 31 Jul 2024.
- Non-certified CMP traffic may get only non-personalised or limited ads.
- UMP is optional: any Google-certified CMP works. Certification is not a full legal compliance audit; you remain responsible.
- For mediation partners outside TCF, the CMP must store the Additional Consent (AC) string (UMP does).
- Test with UMP debug settings: force EEA geography and reset consent between runs.

## Placement rules that keep ratings and accounts safe
| Format | Do | Don't |
|---|---|---|
| Rewarded | Button the player taps, reward stated up front ("Watch ad: +1 life") | Force it; grant before the reward callback |
| Interstitial | Level end / game over, frequency cap, skip first session(s) | On app open, on resume, during play, right after a tap meant for UI |
| Banner | Only if layout reserves space; never overlapping controls | Cover buttons; place where accidental taps happen |
| App open | Only on cold start with a loading screen | On every resume |

Pause game loop and mute audio when a full-screen ad opens; restore after close or failure.

## Children in the audience
- Google Play Families policy: if the target audience includes children, ads shown to children must come only from **Families self-certified ads SDK versions** (list on Play help; the self-certification programme was closed to new applicants as of the last check). Mixed audience → neutral age screen and child-safe ad requests.
- AdMob mediation in such apps must use only self-certified SDKs. Use the SDK's child-directed / under-age-of-consent flags.
- Apple Kids Category (guideline 1.3): no third-party analytics or advertising, except limited contextual ads from services with documented kids practices and human creative review. No ATT tracking.

## Attribution on iOS without tracking
- SKAdNetwork / AdAttributionKit give install attribution without IDFA; include ad networks' SKAdNetwork IDs in `Info.plist` as their docs require. (Exact current versions not re-verified this session; check Apple's AdAttributionKit docs.)
