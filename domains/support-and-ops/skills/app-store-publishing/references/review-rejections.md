# Common rejections and the honest fix

## Apple (App Store Review Guidelines section numbers)
| Guideline | Typical trigger | Fix |
|---|---|---|
| 2.1 App Completeness | crash on launch, broken link, demo account fails, backend down, placeholder text | test release build on a clean device; working demo account in review notes; backend live |
| 2.3 Accurate Metadata | screenshots not of the app, mentions of other platforms, hidden features, wrong age rating | real screenshots; describe what exists; answer age questions honestly |
| 4.2 Minimum Functionality | a website in a web view, no native value | add native features that make sense (offline, notifications, device APIs) or don't ship as an app |
| 3.1.1 In-App Purchase | selling digital content/subscriptions with external payment | use IAP where required; external purchase options vary by storefront and are changing: read the current guideline text for the storefront |
| 4.8 Login Services | third-party/social login only | offer an equivalent login meeting the guideline's privacy criteria (e.g. Sign in with Apple) where required |
| 5.1.1(v) Account deletion | accounts can be created, can't be deleted in app | in-app deletion flow (see privacy-and-accounts.md) |
| 5.1.2 Data Use and Sharing | tracking without ATT, data use not disclosed | ATT prompt before tracking; labels match behaviour |
| 5.1.1 permission strings | vague `NS...UsageDescription` text | say what the feature does with the data, in user language |

## Google Play (Developer Program Policies)
| Area | Typical trigger | Fix |
|---|---|---|
| User Data / Data safety | form doesn't match SDK behaviour, no privacy policy | inventory SDKs; update form; privacy policy URL live |
| Account deletion | no in-app path or no web link | both, declared in Data safety |
| Permissions | broad photo/video, all-files, background location, SMS/call log without core use | use pickers and scoped APIs; fill the declaration forms only when it is the core feature |
| Foreground services | missing foreground service type/justification on newer targets | declare the right type and justification |
| Target API | below the current floor | raise `targetSdk`, test behaviour changes |
| Families | ads/SDKs not certified for kids when targeting children | use Families-compliant SDKs, correct target audience |
| Deceptive behaviour / impersonation | names/icons resembling other brands, misleading claims | original branding, accurate claims |
| Broken functionality | crashes, login wall without test account | test account in App access section |

## Responding
- Read the full message and the cited section; reproduce on the same OS version.
- Fix, then reply briefly: what changed, where to find it, steps for the reviewer.
- Appeal only if the reviewer misunderstood, with screenshots/video as evidence.
- Never resubmit the same binary hoping for a different reviewer; never hide features from review.
