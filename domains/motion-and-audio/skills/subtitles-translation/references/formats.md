# SRT and WebVTT

## SRT
```
1
00:00:01,000 --> 00:00:03,200
First line
second line

2
...
```
- Numbered blocks, comma before milliseconds, blank line between cues, UTF-8.
- Styling: only basic `<i>`, `<b>`, `<u>`, `<font>` (player-dependent). No positioning standard.

## WebVTT (W3C)
```
WEBVTT

00:00:01.000 --> 00:00:03.200 line:10% align:center
First line
```
- Header `WEBVTT`, dot before milliseconds, optional cue identifiers, `NOTE` comments, `STYLE` blocks (CSS `::cue`), `REGION` definitions.
- Cue settings: `line` (line number or percentage of video height), `position` (horizontal percentage), `size`, `align` (start/center/end/left/right), `region` (id), `vertical` (rl/lr).
- Move a cue to the top when on-screen text sits at the bottom: `line:5%` or `line:0`.

## Conversions
- SRT → VTT: `python3 scripts/subcheck.py in.srt --to-vtt out.vtt` (also checks).
- ffmpeg can also convert: `ffmpeg -i in.srt out.vtt`.

## Burn-in with ffmpeg (libass)
```bash
ffmpeg -i video.mp4 -vf "subtitles=subs.srt:force_style='FontName=Helvetica,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=1,Outline=1,Shadow=0,MarginV=60'" -c:a copy out.mp4
```
- Needs an ffmpeg built with libass. Check first: `ffmpeg -hide_banner -filters | grep -w subtitles`. Some packaged builds ship without it (and without `drawtext`); then either use a full build, or render each caption as a transparent PNG from HTML with headless Chrome (see youtube-thumbnail-design's `render_html_png.sh --transparent`) and `overlay` it with `enable='between(t,in,out)'`. (The burn-in command above was not runnable on the test machine's libass-less build; the fallback was.)
- `FontSize` is relative to the script resolution (default 384x288 PlayRes), not pixels; render a frame and check.
- For vertical reels raise `MarginV` so text sits above the bottom UI.
- Keep a thin, clean font with a soft outline for a calm look; heavy boxed captions only if the channel style uses them.

## Platform notes
- YouTube accepts SRT and VTT (and more) as caption tracks.
- Instagram/TikTok: burned-in captions are the reliable way to control look and placement.
