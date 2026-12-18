# Checklists by file type

## Video
- Specs match brief (resolution, fps, duration, codec, pix_fmt, colour tags, audio rate/channels)
- No black/frozen frames, flicker, wrong aspect, leftover watermark or timecode
- Cuts clean; transitions as designed; text inside safe margins; every text frame spelled right
- Captions/subtitles: timing, line length, language, burned-in vs sidecar as briefed
- Loudness and true peak in range; human listened (clipping, hum, sync)

## Image sequence / render
- Frame range complete; no zero-byte or undersized frames; same resolution and bit depth
- Spot-open first, last, flagged and random frames; noise/fireflies, missing textures
- Naming and padding consistent (`shot010_0001.exr`)

## Audio
- Format, sample rate, bit depth, channels; no clipping; silence head/tail as briefed; loudness measured

## PDF / document
- Page count and size; fonts embedded; links and anchors work; images sharp; no placeholder text
- Names, dates, figures match source; table of contents numbers right; metadata title/author sane
- Accessibility if required: tags, reading order, alt text, document language (WCAG 2.2, PDF/UA)

## Print file
- Bleed and crop marks as printer spec; CMYK or named colour space as briefed; resolution ≥ printer minimum; overprint/black checked; fonts outlined or embedded

## 3D export / asset
- Unit scale and axis orientation; polygon/texture budget; no missing textures; naming; format opens in target viewer

## Design file
- Layers named, fonts listed, linked assets present, export sizes and formats per brief, colour mode

## Translation / copy
- Glossary terms, names and numbers; length fits layout; no untranslated strings; locale formats (dates, currency symbols without prices claims)
