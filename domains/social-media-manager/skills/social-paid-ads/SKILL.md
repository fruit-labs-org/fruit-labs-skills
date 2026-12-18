---
name: social-paid-ads
description: Plans and sets up paid social and search ad campaigns on Meta (Facebook, Instagram) and Google (Search, Performance Max, Demand Gen, YouTube) with the right objective, account structure, audiences, creative specs, tracking and a policy pre-check including special ad categories. Use when the user asks to run ads, boost a post, set up a Meta or Google ad campaign, promote a reel or video, write ad copy, pick an ad objective, or asks why an ad was rejected. It plans and drafts; the user launches and pays.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Paid ad campaigns (Meta and Google basics)

You get a campaign plan the user can build in Ads Manager or Google Ads in under an hour: objective, structure, audiences, placements, creative set with specs, ad copy, tracking checklist, a policy pre-check and a test plan. The agent never launches, never enters payment details and never changes a live budget; the user does that. Policy and legal points are a checklist, not legal advice: the user confirms with the platform's current policy pages and, for regulated products, with a professional.

## Intake
1. **What single business result do you want?** (sales, leads, app installs, site visits, video views/awareness). Default: the one closest to revenue that the user can measure.
2. **Where does the conversion happen and is tracking in place?** (Meta Pixel + Conversions API, Google tag / GA4 conversions). Default: check first; no conversion campaign without working tracking.
3. **Is the product in a special or restricted category?** (housing, employment, financial products and services, social issues/elections/politics; alcohol, health, gambling and similar on Google). Default: ask every time.
4. **Budget shape and duration?** Only daily vs lifetime and dates; never discuss amounts in this skill's outputs. Default: daily budget, 14-day first flight.
5. **Audience and geography?** Default: country/city + broad targeting with Advantage+ / automated audiences, plus a retargeting set.
6. **Creative available?** Default: reuse the best organic posts (proven hooks) in 9:16, 4:5 and 1:1.

## Output levels
- `quick`: objective + structure + 3 ad drafts.
- `standard` (default): quick + audiences, placements, creative spec table, tracking checklist, policy pre-check, naming convention.
- `detailed`: standard + test plan (one variable per ad set), KPI targets from baseline, retargeting flow, landing-page checklist.
- `expert`: detailed + cross-platform plan (Meta + Google), measurement caveats (attribution windows, modeled conversions), scaling and kill rules.
- Audience: `beginner` explains each setting; `pro` is the build sheet; `client-ready` adds rationale and an approval line.

## Workflow
1. **Pick the objective** (it decides what the algorithm optimises for):
   - Meta (6 objectives): Awareness, Traffic, Engagement, Leads, App promotion, Sales. Use Sales/Leads only with working conversion tracking; Engagement for video views; Awareness for reach.
   - Google: Search (intent keywords), Performance Max (all inventory from one goal; exact-match Search keywords take priority), Demand Gen (YouTube incl. Shorts, Discover, Gmail; replacing Display campaigns), Video (YouTube).
2. **Declare special ad categories (Meta)** before anything else if the ad is about housing, employment, financial products and services, or social issues/elections/politics. Housing, employment and financial ads get limited targeting (age, gender, postcode, lookalikes and some exclusions restricted). Political/issue ads also need advertiser authorisation and a "Paid for by" disclaimer. Getting this wrong gets the account restricted.
3. **Structure** (keep it simple; fewer ad sets learn faster):
   - 1 campaign per objective.
   - 1–3 ad sets (broad prospecting, retargeting, optionally one interest/lookalike test).
   - 3–6 ads per ad set (different hooks, same offer).
   - Naming: `<YYYYMM>_<objective>_<geo>_<audience>_<creative-hook>`.
4. **Creative set** (see `references/creative-specs.md`):
   - 9:16 1080x1920 for Reels/Stories/Shorts; 4:5 1080x1350 for feeds; 1:1 as fallback; 16:9 for YouTube in-stream.
   - Hook in the first 1–2 s, product visible early, captions burned in (most watch muted), one message per ad.
   - Keep text away from the top ~14% and bottom ~35% of 9:16 (UI overlays).
   - Style: simple and elegant, product-first, few transitions, soft music, thin right-aligned titles. Calm ads read as premium.
5. **Copy**: primary text (hook in first line), headline, description, CTA button. Google responsive search ads: up to 15 headlines (30 chars) and 4 descriptions (90 chars); check in the UI.
6. **Tracking checklist**: Pixel/CAPI or Google tag firing on the conversion page (test with the platform's test tools), UTM parameters `utm_source,utm_medium,utm_campaign,utm_content`, conversion events prioritised, landing page loads fast on mobile.
7. **Policy pre-check** (see `references/policy-checklist.md`): prohibited content, restricted content, personal-attribute wording ("Are you depressed?" style is rejected), before/after claims, landing-page match, trademark use, music licence covers paid use.
8. **Test plan**: one variable per test (hook, or audience, or placement), run until each ad has enough results to compare; kill rules written in advance.
9. **Hand the build sheet to the user** to create, review and launch. Never press Publish, add payment methods or change budgets yourself.

## Quality bar
- [ ] Objective matches the business result and tracking for it is verified working.
- [ ] Special ad category declared (or confirmed not applicable) and written in the plan.
- [ ] Every creative exists in each required aspect ratio with text inside safe zones.
- [ ] Captions burned into every video ad.
- [ ] Every claim in the ad is supported on the landing page.
- [ ] Music and footage licences cover paid advertising use.
- [ ] Naming convention applied to every campaign/ad set/ad.
- [ ] UTMs on every link; one test variable per ad set.
- [ ] Policy checklist completed; user told to confirm against current policy pages.
- [ ] No prices, budgets or payment details in shared documents unless the user adds them.

## Common mistakes
- **Sales objective without working tracking.** The algorithm has nothing to learn from. Verify the event fires first.
- **Missing special ad category.** Ads get rejected or the account restricted. Ask every time.
- **Too many ad sets with tiny budgets.** None exits learning. Consolidate.
- **Music licence for organic only.** Stock music licences can exclude paid ads; check before boosting.
- **Text in UI zones.** Headlines hidden behind the caption bar or buttons on Reels.
- **Personal-attribute copy.** "You have back pain?" implies knowledge of the viewer; rewrite as a general statement.
- **Boosting from the app** when you need conversion optimisation; boost is fine for engagement but limited for sales.
- **Changing ads every day.** Each significant edit resets learning; batch changes.

## Verify before done
1. Show the build sheet table (campaign → ad sets → ads) and check names against the convention.
2. Run each ad through `references/policy-checklist.md` and show yes/no per item.
3. Check creative files: `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,duration -of csv=p=0 ad_*.mp4` and confirm ratios and durations.
4. Confirm with the user that tracking test events were seen in Events Manager / Google Ads conversions (screenshot from the user).

## Handover
- `ads_plan_<campaign>.md`: objective, structure, audiences, placements, tests, kill rules, policy pre-check.
- `ads_build_sheet.csv`: one row per ad with name, ad set, creative file, primary text, headline, CTA, URL with UTMs.
- Creative files per aspect ratio.
- A list of steps only the user can do: payment, launch, account verification, political authorisation.

## Examples
1. "Promote our new product film on Instagram and Facebook to drive site visits." → Traffic (or Sales if tracking works), broad + retargeting ad sets, 9:16/4:5 cuts, 3 hooks.
2. "Set up Google ads for our interior design studio in one city." → Search campaign with intent keywords, RSA copy, location settings, call/lead conversion checklist.
3. "Our ad was rejected, here's the text." → policy diagnosis (likely personal attributes or claims), compliant rewrite, appeal steps.
4. "We're a recruitment agency and want job ads on Meta." → Employment special ad category declared, targeting limits explained, compliant copy.

## References
- `references/creative-specs.md`: sizes, safe zones, lengths per placement; read when making creatives.
- `references/policy-checklist.md`: pre-launch policy checklist for Meta and Google; read before every launch.
- `references/sources.md`: sources.
