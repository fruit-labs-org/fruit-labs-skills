# Push notifications (FCM + APNs)

## Architecture

```
App ──register──▶ OS (FCM token / APNs token) ──▶ App ──POST /devices──▶ API (device_tokens)
Admin "Send" ──▶ API ──enqueue──▶ worker ──FCM HTTP v1──▶ FCM ──▶ Android
                                         └─(FCM forwards via APNs .p8, or direct APNs)──▶ iOS
```

## Setup checklist

- Firebase project with Android app (package name) and iOS app (bundle ID).
- iOS: Push Notifications capability + Background Modes → Remote notifications; APNs **auth key** (`.p8`, token-based) uploaded to Firebase (one key works for sandbox and production, all apps in the team).
- Server: service account JSON with FCM permission stored as secret (`FCM_SERVICE_ACCOUNT_JSON` or a file path env var). The legacy FCM API (server key) is shut down; use HTTP v1 with OAuth2, or the Firebase Admin SDK which manages tokens.
- Android 13+: request `POST_NOTIFICATIONS` at runtime. Create notification channels (Android 8+) with sensible importance.

## device_tokens table

| column | notes |
|---|---|
| id | pk |
| user_id | nullable for anonymous |
| token | unique |
| platform | `android`/`ios` |
| app_version, locale | for segmentation |
| last_seen_at | update on app open |

Delete a token when FCM returns `UNREGISTERED` (or HTTP 404) or APNs returns 410. Prune tokens not seen for 60+ days.

## FCM HTTP v1 request

```
POST https://fcm.googleapis.com/v1/projects/<project-id>/messages:send
Authorization: Bearer <short-lived OAuth2 token, scope https://www.googleapis.com/auth/firebase.messaging>

{
  "message": {
    "token": "<device token>",
    "notification": { "title": "Order ready", "body": "Your order #123 is ready for pickup" },
    "data": { "route": "/orders/123" },
    "android": { "priority": "HIGH", "notification": { "channel_id": "orders" } },
    "apns": { "payload": { "aps": { "sound": "default" } } }
  }
}
```

- Use `data.route` for deep linking on tap; handle in foreground, background and terminated states.
- For topics/broadcast: subscribe devices to topics, or batch per-token sends in a worker (respect FCM quotas; back off on 429/5xx).

## Expo option

- `expo-notifications` → `getExpoPushTokenAsync({ projectId })` → send via Expo push API (`https://exp.host/--/api/v2/push/send`), which wraps FCM/APNs. Check receipts and remove `DeviceNotRegistered` tokens. Upload FCM credentials and APNs key to EAS.
- Or `getDevicePushTokenAsync()` and send through FCM/APNs yourself.

## Testing matrix

| State | Android | iOS |
|---|---|---|
| Foreground | shows in-app banner (you render it) | `willPresent` handler decides |
| Background | system tray | notification center |
| Killed | system tray, tap cold-starts to route | same |
| Permission denied | no crash, settings hint | same |

Test iOS on a real device with a TestFlight (production APNs) build before release.

## Content rules

- Transactional push needs no extra opt-in beyond OS permission; marketing push needs explicit consent (App Store 4.5.4) and an opt-out in settings.
- Never put personal or sensitive data in the payload text shown on the lock screen.
