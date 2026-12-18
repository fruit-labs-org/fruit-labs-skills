# Sources (checked 2026-12-18)

- YouTube Help, "Recommended upload encoding settings": container, H.264 High profile, closed GOP of half the frame rate, 4:2:0, AAC/Opus 48 kHz, SDR bitrates, BT.709. https://support.google.com/youtube/answer/1722171
- YouTube Help, Shorts up to 3 minutes for square/vertical uploads (from 15 Oct 2024). https://support.google.com/youtube/answer/15424877
- Meta Ads Guide, Instagram Reels: 9:16, 1440x2560, up to 4 GB, keep 14 % top / 35 % bottom / 6 % sides free of text. https://www.facebook.com/business/ads-guide/update/video/instagram-reels
- FFmpeg codecs documentation: `prores_ks` profiles (`proxy`…`4444xq`), `vendor`, `alpha_bits`; libx264/libx265 `crf`, `preset`, `x265-params`. https://ffmpeg.org/ffmpeg-codecs.html
- Local verification with ffmpeg 9.1 (`ffmpeg -h encoder=hevc_videotoolbox`): VideoToolbox options `profile`, `allow_sw`, `realtime`, `constant_bit_rate`, `prio_speed`, `alpha_quality`.
- Proven method: the grade string, title timings, master settings and measured sizes come from finished 4K product films (anonymised).

Not verified against an official 2026 page (use with care): the claim that 4K uploads get a better YouTube encoding ladder.
