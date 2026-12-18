# Sources (checked 2026-12-18)

- Instagram sharing to Feed via Android intent (ACTION_SEND + EXTRA_STREAM): https://developers.facebook.com/docs/instagram-platform/sharing-to-feed
- Instagram sharing to Reels from Android (com.instagram.share.ADD_TO_REEL): https://developers.facebook.com/docs/android/sharing-to-reels-instagram
- Instagram scheduling up to 75 days in the app: https://help.instagram.com/iphone-app/439971288310029
- Instagram content publishing API and limits (100 per 24 h in current docs; read content_publishing_limit): https://developers.facebook.com/docs/instagram-platform/content-publishing/ , https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/content_publishing_limit
- Instagram 5-hashtag caption limit: https://www.socialmediatoday.com/news/instagrams-implementing-new-limits-on-hashtag-use/808309/
- ADBKeyBoard IME (ADB_INPUT_TEXT / ADB_INPUT_B64, ime reset): https://github.com/senzhk/ADBKeyBoard
- `input text` escaping (spaces as %s, metacharacters): https://www.codegenes.net/blog/adb-shell-input-text-with-space/ , https://pypi.org/project/adbescapes
- MediaScanner broadcast deprecation (API 29): https://developer.android.com/reference/android/provider/MediaStore
- Proven practice: real Reel launches posted over ADB (anonymised).

Not verified on a device in this pass: the exact `content query --where` quoting and the `am start ... -p com.instagram.android` screen on current Instagram versions. The script is dry-run by default for this reason; test on the user's phone with screenshots.
