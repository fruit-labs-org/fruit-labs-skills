# Payments and orders (custom build, Next.js 16 + Stripe + Postgres)

## Schema (essentials)

```sql
create table variants (
  id bigint generated always as identity primary key,
  product_id bigint not null references products(id),
  sku text unique not null,
  price_minor integer not null check (price_minor >= 0),   -- e.g. cents
  currency char(3) not null,
  stock integer not null check (stock >= 0)
);
create table orders (
  id uuid primary key default gen_random_uuid(),
  status text not null default 'pending'
    check (status in ('pending','paid','fulfilled','partially_refunded','refunded','cancelled','payment_failed')),
  email text,
  total_minor integer, tax_minor integer, shipping_minor integer, currency char(3),
  stripe_checkout_session_id text unique,
  stripe_payment_intent_id text unique,
  created_at timestamptz default now(), paid_at timestamptz
);
create table order_items (
  order_id uuid references orders(id), variant_id bigint references variants(id),
  name_snapshot text not null, unit_price_minor integer not null, quantity integer not null check (quantity > 0)
);
create table processed_events (event_id text primary key, received_at timestamptz default now());
```

## Create the Checkout Session (Server Action / Route Handler)

```ts
import Stripe from "stripe";
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function createCheckout(cart: { variantId: number; qty: number }[]) {
  // 1. load variants from DB by id; reject unknown ids, qty <= 0, qty > stock
  // 2. insert order (status 'pending') + order_items with name/price snapshots -> orderId
  const session = await stripe.checkout.sessions.create({
    mode: "payment",
    line_items: items.map(v => ({
      quantity: v.qty,
      price_data: { currency: v.currency, unit_amount: v.price_minor, product_data: { name: v.name } },
    })),
    automatic_tax: { enabled: true },                       // if Stripe Tax is set up
    shipping_address_collection: { allowed_countries: ["<ISO-2>"] },
    shipping_options: [{ shipping_rate: process.env.STRIPE_SHIPPING_RATE_STANDARD! }],
    client_reference_id: orderId,
    metadata: { order_id: orderId },
    success_url: `${origin}/order/${orderId}?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${origin}/cart`,
  }, { idempotencyKey: `checkout-${orderId}` });
  // 3. save session.id on the order; redirect to session.url
}
```

Shipping options apply in `payment` mode. With `automatic_tax`, tax location comes from the shipping address (or billing if none). Set the tax behaviour on prices/shipping rates.

## Webhook handler (`app/api/stripe/webhook/route.ts`)

```ts
export async function POST(req: Request) {
  const raw = await req.text();                                   // raw body: required for signature check
  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(raw, req.headers.get("stripe-signature")!, process.env.STRIPE_WEBHOOK_SECRET!);
  } catch { return new Response("bad signature", { status: 400 }); }

  await db.transaction(async (tx) => {
    const inserted = await tx.query(
      "insert into processed_events(event_id) values ($1) on conflict do nothing returning event_id", [event.id]);
    if (inserted.rowCount === 0) return;                          // duplicate: already handled

    switch (event.type) {
      case "checkout.session.completed":
      case "checkout.session.async_payment_succeeded": {
        const s = event.data.object as Stripe.Checkout.Session;
        if (s.payment_status !== "paid") break;                   // delayed methods: wait for async_payment_succeeded
        // update orders set status='paid', totals from s.amount_total / s.total_details, paid_at=now()
        //   where id = s.metadata.order_id and status = 'pending'
        // decrement stock with conditional update; if it fails -> flag order for manual review/refund
        // enqueue confirmation + owner emails (job table), don't send inline
        break;
      }
      case "checkout.session.async_payment_failed": /* status='payment_failed' */ break;
      case "checkout.session.expired": /* status='cancelled', release reservation */ break;
      case "charge.refunded": /* refunded / partially_refunded */ break;
    }
  });
  return new Response(null, { status: 200 });
}
```

Rules from Stripe docs: verify the signature before anything else; if the event was already processed, return 200 to stop retries; the fulfilment function must be safe to call more than once for the same session. Use separate signing secrets for CLI forwarding and dashboard endpoints.

## Order state machine

```
pending ──paid webhook──▶ paid ──mark shipped──▶ fulfilled
   │                        │                        │
   ├─expired/failed─▶ cancelled / payment_failed     └─refund─▶ partially_refunded / refunded
```

Only transitions listed are allowed; enforce with `where status = '<expected>'` in updates.

## Refunds

`stripe.refunds.create({ payment_intent, amount }, { idempotencyKey: \`refund-${orderId}-${n}\` })`. Update order status from the `charge.refunded` webhook, not from the API response alone.

## Stock

- Simple: decrement on payment (risk: oversell during checkout; handle by refund + apology flow).
- Better: reserve on Checkout creation with an expiry equal to the session expiry; release on `checkout.session.expired`.
- Always `UPDATE … WHERE stock >= qty` and check affected rows.

## Testing with Stripe CLI

```bash
stripe login
stripe listen --forward-to localhost:3000/api/stripe/webhook   # prints a whsec_ for local use
stripe trigger checkout.session.completed
stripe events resend <evt_id>                                    # duplicate delivery test
```

`stripe trigger` creates fixture objects without your `metadata.order_id`: the handler must log and skip unknown orders rather than crash. For a full-path test, run a real test-mode checkout from the local cart with test card `4242 4242 4242 4242`, then resend that event.
