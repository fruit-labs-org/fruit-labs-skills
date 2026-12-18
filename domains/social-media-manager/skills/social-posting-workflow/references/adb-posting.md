# ADB-assisted posting: commands and pitfalls

Only on the user's own phone, with USB debugging enabled by them. Never bypass app or platform rules. Post only after explicit approval for that post.

## Setup
- `adb devices -l` shows exactly one `device` (not `unauthorized`). With several, set `ADB_SERIAL`.
- Screen resolution for tap maths: `adb shell wm size`.
- Keep the phone unlocked and screen-on for the session (the user sets this).

## Steps (raw commands)
```bash
adb push final_reel.mp4 /sdcard/Movies/final_reel.mp4
adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/Movies/final_reel.mp4
adb shell content query --uri content://media/external/video/media --projection _id:_data --where "\"_data='/sdcard/Movies/final_reel.mp4'\""
adb shell am start -a android.intent.action.SEND -t video/mp4 \
  --eu android.intent.extra.STREAM content://media/external/video/media/<id> \
  --grant-read-uri-permission -p com.instagram.android
adb exec-out screencap -p > shots/01_share.png
adb shell input tap <x> <y>
```
- The scan broadcast is deprecated since Android 10 (API 29) but still works on many phones; avoid the storage root, use `/sdcard/Movies` or `/sdcard/DCIM`. If the file doesn't show, open it once in the Files app.
- Instagram documents sharing with an implicit `ACTION_SEND` intent and `EXTRA_STREAM`, and a separate Reels action `com.instagram.share.ADD_TO_REEL` for apps. Test which screen opens on the user's phone; app flows change.

## Typing text
| Problem | Cause | Fix |
|---|---|---|
| Spaces split words or vanish | shell splitting | send `%s` for each space |
| `#` dropped (seen on real posting runs) | device-side shell parsing and the keyboard's hashtag autocomplete | never send `#` via `input text` |
| `%`, quotes, `&`, `;`, `<`, `>` break | shell metacharacters | avoid; use ADBKeyBoard or type by hand |
| Non-ASCII / emoji fail | `input text` is ASCII-only | ADBKeyBoard `ADB_INPUT_B64` |
| Brand name changed | phone keyboard autocorrect | read the screenshot; fix by hand |
| Hashtag replaced by suggestion | autocomplete on space | type tags by hand or via ADBKeyBoard |

### ADBKeyBoard (optional, the user installs it on their phone)
```bash
adb shell ime enable com.android.adbkeyboard/.AdbIME
adb shell ime set com.android.adbkeyboard/.AdbIME
adb shell am broadcast -a ADB_INPUT_B64 --es msg "$(printf '%s' 'Caption #tag' | base64)"
adb shell ime reset          # back to the normal keyboard
```
It bypasses keyboard autocorrect. Still check the screenshot.

## Screenshot discipline
- After every step: `adb exec-out screencap -p > shots/NN_step.png`, then open and read it.
- Before the final Share: show the screenshot to the user and wait for a yes.
- After posting: screenshot the published post.
