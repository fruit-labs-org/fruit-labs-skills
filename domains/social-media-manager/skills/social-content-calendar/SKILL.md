---
name: social-content-calendar
description: Plans a month of social media content as a dated calendar with pillars, formats, captions-to-write and production owners, for Instagram, YouTube, LinkedIn, Facebook and similar. Use when the user asks for a content plan, content calendar, posting schedule, monthly social plan, "what should we post this month", a reel pack plan, or a campaign rollout across platforms. Produces a CSV/sheet calendar plus a one-page plan that a team or another agent can execute.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Monthly content plan and calendar

You get a one-page monthly plan and a dated calendar (CSV that opens in any sheet tool). Every row is executable: a date, a platform, a format with its spec, a pillar, a hook, the asset to produce, who makes it and its status. The standard: a stranger could produce and post the whole month from the calendar without asking a question, and the plan ties every post to one of 3–4 measurable goals.

## Intake
Ask only what changes the plan. Defaults let you proceed when the user says "you decide".
1. **Goal for the month?** Default: grow reach on short video plus one conversion action (site visits or enquiries).
2. **Platforms?** Default: Instagram (Reels + feed) and YouTube (Shorts + one long video), LinkedIn if B2B.
3. **Capacity: how many finished assets per week can the team really make?** Default: 3 short videos + 2 stills/carousels per week. Plan to capacity, not ambition.
4. **Fixed dates:** launches, events, holidays, sales? Default: check the national holiday calendar for the audience's country and ask.
5. **Brand voice and no-go topics?** Default: calm, plain, confident; no politics, no competitor bashing.
6. **Existing assets to reuse** (films, photos, testimonials)? Default: cut one long piece into 4–8 shorts.

## Output levels
- `quick`: pillars + a 4-week grid (one line per post).
- `standard` (default): one-page plan + full calendar CSV (columns below) + a hook for every post.
- `detailed`: standard + draft captions for every post + a production schedule (shoot/edit/review deadlines working back from post dates).
- `expert`: detailed + a test plan (one variable per week), KPI targets per pillar from last month's baseline, and a repurposing map (one hero asset → every cut).
- Audience switch: `beginner` explains each format and why; `pro` is the bare calendar; `client-ready` adds a cover page, approval column and no internal notes.

## Workflow
1. **Baseline.** Pull last month's numbers if they exist (see `social-analytics-report`): best 3 and worst 3 posts by views and by saves/shares. Note the format and hook of each.
2. **Pick 3–4 pillars** and a share for each, for example:
   - Showcase (the work/product itself) 40%
   - Process / behind the scenes 25%
   - Proof (results, testimonials, case notes) 20%
   - Community / timely 15%
3. **Set cadence to capacity.** Typical sustainable cadences:
   - Instagram: 3–5 Reels/week, 1–2 carousels, Stories daily when there is something real.
   - YouTube: 1 long video/2–4 weeks, Shorts cut from it.
   - LinkedIn: 2–3 posts/week, text or native video.
4. **Anchor fixed dates first** (launches, events), then fill the hero slots (one hero asset per week), then the supporting cuts.
5. **Write the calendar** as `calendar_<YYYY-MM>.csv` with these columns:
   `date,weekday,time_local,platform,format,spec,pillar,hook,asset_needed,source_asset,owner,status,caption_ref,link,notes`
   - `format`: reel | short | carousel | still | story | long-video | text-post
   - `spec`: for example `9:16 1080x1920 ≤90s` or `4:5 1080x1350`
   - `status`: idea → scripted → shot → edited → approved → scheduled → posted
   See `examples/calendar_sample.csv`.
6. **Hooks.** One line per post, written as the first 1–2 seconds on screen or the first 125 characters of caption. Rotate hook types: a result first, a question, a "before/after", a number.
7. **Production schedule.** Work back from each post date: approval 2 working days before, edit 4 days before, shoot 7 days before. Flag weeks where capacity is exceeded.
8. **Creative direction for every video** (from senior review feedback): simple and elegant, product-first, few transitions (straight cuts beat effects), soft music under the picture, titles on the right side in a thin font, one idea per post.
9. **Write the one-page plan** `plan_<YYYY-MM>.md`: goal, KPIs, pillars and shares, cadence, hero assets, fixed dates, test of the month, risks.
10. Hand captions to `social-captions-hashtags`, posting to `social-posting-workflow`.

## Quality bar
- [ ] Every post maps to exactly one pillar and the pillar shares are within ±10% of the plan.
- [ ] Every row has date, time zone, platform, format and a real spec (aspect ratio + resolution).
- [ ] Posts per week ≤ the capacity the user stated.
- [ ] Every fixed date (launch, holiday, event) appears and has a lead-up post.
- [ ] Every video row names the source asset or a shoot; no "TBD" in `asset_needed` for week 1.
- [ ] KPI targets are numbers with a baseline, not adjectives.
- [ ] One test variable per week at most, written down (hook type, length, posting time).
- [ ] No more than 5 hashtags planned for any Instagram post (current platform limit for captions).
- [ ] Calendar opens cleanly as CSV (UTF-8, comma-separated, one header row).

## Common mistakes
- **Planning to ambition, not capacity.** Teams plan 20 Reels and ship 6, then the calendar is abandoned in week 2. Ask capacity first and leave one buffer slot per week.
- **Same hook type every day.** Reach decays when every post opens the same way. Rotate hook types and track which wins.
- **Holidays found too late.** Add them before anything else; production needs 7+ days.
- **No source asset.** "Reel about quality" is not a task. Name the footage or the shoot.
- **Over-produced edits.** Many transitions, loud music and centred bold titles look cheap. Reviewers consistently prefer calm, product-first cuts with soft music and thin right-aligned titles.
- **Time zones missing.** A scheduler set to the wrong zone posts at 3 a.m. Put the zone in the header row note and in `time_local`.
- **Copying last month blind.** Keep what worked, drop the bottom 3 formats, test one new thing.

## Verify before done
1. Open the CSV with a parser and show the row count per week and per pillar:
   `python3 -c "import csv,collections;r=list(csv.DictReader(open('calendar_2027-01.csv')));print(len(r));print(collections.Counter(x['pillar'] for x in r))"`
2. Check weekly totals against the stated capacity and show the table.
3. List every fixed date and the row that covers it.
4. Proofread the hooks against the brand voice and no-go list from intake.

## Handover
- `plan_<YYYY-MM>.md`: one-page plan (goal, KPIs, pillars, cadence, tests, risks).
- `calendar_<YYYY-MM>.csv`: the executable calendar.
- `production_<YYYY-MM>.md` (detailed+): shoot/edit/approve deadlines.
- A note on what needs the user's approval before anything is scheduled.

## Examples
1. "Plan January for our furniture studio's Instagram and YouTube. We can make 3 reels a week." → plan + CSV with 12–13 reels, 1 long video, pillars and hooks.
2. "Make a content calendar for a product launch on the 14th, B2B, LinkedIn and Instagram." → teaser/launch/proof sequence around the 14th, LinkedIn text posts plus native video.
3. "We have one 90-second brand film. Turn it into a month of posts." → repurposing map: 6–8 cuts (9:16, 4:5, 16:9), stills, a behind-the-scenes carousel, dated.
4. "You decide, keep it simple, detailed level." → defaults applied, draft captions for every post, production schedule.

## References
- `references/formats-and-cadence.md`: format specs and cadence guidance per platform; read when filling `spec` and cadence.
- `references/sources.md`: sources and what each supports.
- `examples/calendar_sample.csv`: the column layout with sample rows.
