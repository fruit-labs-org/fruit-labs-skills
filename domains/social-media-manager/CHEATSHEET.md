# Social media manager: cheat sheet

## Hard rules
- Post, send or launch only with the user's explicit yes for **that** item, after they saw the final screen.
- Drafts are drafts: say "nothing has been sent".
- No prices, budgets or payment details in shared docs; the user launches ads and pays.
- Policy/legal points are checklists; the user confirms with the platform and a professional.

## Creative direction (senior review)
- Simple and elegant, product-first, like a premium brand ad.
- Few transitions: straight cuts.
- Soft music, under the picture and SFX.
- Titles on the right side, thin font, one line + one subline.

## Limits to remember (check in app; they change)
- Instagram caption 2,200 chars, ~125 visible; **max 5 hashtags** per Reel/post caption.
- YouTube title 100 chars (keywords in first ~70); description 5,000; chapters: 00:00 first, ≥3, each ≥10 s.
- LinkedIn post 3,000 chars; ~210 visible on desktop.
- Reels 9:16 1080x1920; keep text out of top ~14% and bottom ~35%; feed 4:5 1080x1350.
- Instagram app scheduling up to 75 days ahead; always write the time zone.

## Copy
- Hook first, credit last: `Music: <Artist> – <Track> (<licence>)`.
- No hype words, no emoji in professional copy.
- Check: `python3 social-captions-hashtags/scripts/check_copy.py copy.md --names "<Exact Name>"`.

## Messages
```
Hello <name>,
Our new film, <Title>, is now live:
<link>
Watch in 4K with headphones.
Thank you for <...>.
```

## Analytics
- Instagram **Views** (all plays/displays incl. repeats) replaced Impressions/Plays. Reach = unique accounts.
- Use medians; show n; separate paid and organic; flag definition changes.
- Exactly 3 actions: keep, stop, test.

## Paid ads
- Meta objectives: Awareness, Traffic, Engagement, Leads, App promotion, Sales.
- Special ad categories: Housing, Employment, Financial products and services, Social issues/elections/politics. Ask every time.
- Google: Search, Performance Max, Demand Gen (YouTube/Shorts, Discover, Gmail), Video.
- No conversion objective without a verified tracking event. Captions burned in. Music licence must cover paid use.

## ADB posting (Android)
```bash
S=social-posting-workflow/scripts/adb_post.sh   # dry-run unless --run
$S --run push final.mp4
$S --run scan /sdcard/Movies/final.mp4
$S --run find-id /sdcard/Movies/final.mp4
$S --run share content://media/external/video/media/<id>
$S --run shot step        # after EVERY step, then look at it
$S --run tap <x> <y>      # coordinates from the latest screenshot
```
- `input text` drops `#`; spaces need `%s`; ASCII only.
- Keyboard autocorrects brand names and autocomplete eats hashtags: read the screenshot.
- Optional ADBKeyBoard: `type-b64`, then `adb shell ime reset`.
- Stop before Share. Ask. Then tap.
