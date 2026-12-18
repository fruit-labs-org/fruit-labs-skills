# In-app purchases

## Product types → design
| Type | Example | Server needed? |
|---|---|---|
| Non-consumable | Remove ads, unlock full game | Optional (store restores it) |
| Consumable | Coins, gems, lives | Yes, to validate and grant once |
| Subscription | VIP, battle pass | Yes (renewals, grace periods, refunds) |

## Google Play Billing
- Library deprecation cycle is two years. Deadlines for new apps and updates: v6 → 31 Aug 2025; v7 → 31 Aug 2026 (extension to 1 Nov 2026); v8 → 31 Aug 2027; v9 → 31 Aug 2028. As of Dec 2026, use **v8 or newer** (v9 recommended for new work).
- If Play Console still warns after upgrading, confirm `com.google.android.play.billingclient.version` survived manifest merging.
- Flow: connect `BillingClient` → query product details → launch billing flow → on `PURCHASED` verify on server (Play Developer API `purchases.products`/`purchases.subscriptionsv2`) → grant → **acknowledge or consume within 3 days** (else auto-refund).
- Handle `PENDING` purchases (cash payment methods): don't grant until `PURCHASED`.
- Subscribe to Real-time Developer Notifications (Pub/Sub) for refunds, revocations, renewals; poll the Voided Purchases API for refunds.

## Apple StoreKit 2
- `Product.products(for:)` → `product.purchase()` → `VerificationResult` (`.verified` / `.unverified`) → grant → `transaction.finish()`.
- Start a `Transaction.updates` listener at launch (purchases from other devices, Ask to Buy, refunds).
- Entitlements: iterate `Transaction.currentEntitlements` on launch; "Restore Purchases" calls `AppStore.sync()`.
- Server: send `jwsRepresentation` to your server; verify with Apple's **App Store Server Library** (`verifyAndDecodeTransaction`), available in several languages. Use the App Store Server API for history/status and **App Store Server Notifications V2** (signed JWS) for refunds/renewals.
- `verifyReceipt` is deprecated (no end-of-life date announced at last check): don't build new code on it.
- Test locally with a StoreKit configuration file in Xcode, then Sandbox and TestFlight.

## Randomised paid items (loot boxes, gacha)
- Apple 3.1.1: "must disclose the odds of receiving each type of item to customers prior to purchase."
- Google Play: randomised virtual items for purchase must clearly disclose the odds in advance of purchase.
- UK ASA said it monitors app-store listings for loot-box disclosure from 26 May 2026.
- Several countries regulate or restrict paid loot boxes; laws change. Provide structure and get a lawyer to review per market. Safer default: sell direct items, not random ones.
- Show odds on the purchase screen, per item type/rarity, summing to 100%; log the odds version served.

## Rules
- Digital goods and features must use store IAP (Apple 3.1.1; Play Payments policy). External purchase links on iOS are allowed in the US storefront and via entitlements elsewhere; follow current store terms and document the choice.
- Prices, currencies and taxes are set in store consoles; never hard-code prices in UI — read localised prices from the store.
