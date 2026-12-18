#!/usr/bin/env python3
"""Stdlib-only demo of payment webhook / callback signature checks.

Schemes (as documented by each gateway, see references/webhook-verification.md):
  stripe            Stripe-Signature: t=<ts>,v1=<hex>  HMAC-SHA256(secret, f"{t}.{raw_body}")
  razorpay-webhook  X-Razorpay-Signature: HMAC-SHA256(webhook_secret, raw_body)
  razorpay-payment  razorpay_signature == HMAC-SHA256(key_secret, f"{order_id}|{payment_id}")
  toyyibpay         hash == MD5(userSecretKey + status + order_id + refno + "ok")

PayPal is not here on purpose: use the verify-webhook-signature API or PayPal's
certificate-based self-verification, never a home-made shortcut.

Usage:
  python3 verify_webhook_sig.py selftest
  python3 verify_webhook_sig.py stripe   --body FILE --header 't=...,v1=...' [--tolerance 300]
  python3 verify_webhook_sig.py razorpay-webhook --body FILE --signature HEX
  python3 verify_webhook_sig.py razorpay-payment --order-id ID --payment-id ID --signature HEX
  python3 verify_webhook_sig.py toyyibpay --status 1 --order-id X --refno Y --hash HEX

Secrets come from env vars only (never argv, never files in the repo):
  STRIPE_WEBHOOK_SECRET, RAZORPAY_WEBHOOK_SECRET, RAZORPAY_KEY_SECRET, TOYYIBPAY_USER_SECRET_KEY
Exit code 0 = valid, 1 = invalid, 2 = usage/config error. Reads files; never writes or deletes.
"""
import argparse
import hashlib
import hmac
import os
import sys
import time


def _hmac_hex(secret: str, message: bytes) -> str:
    return hmac.new(secret.encode(), message, hashlib.sha256).hexdigest()


def verify_stripe(raw_body: bytes, header: str, secret: str, tolerance: int = 300, now=None) -> bool:
    """Accept if any v1 matches and the timestamp is within tolerance. Ignore v0 and unknown keys."""
    if tolerance <= 0:
        raise ValueError("tolerance must be > 0 (0 disables the replay check)")
    ts, sigs = None, []
    for part in header.split(","):
        key, _, value = part.strip().partition("=")
        if key == "t":
            ts = value
        elif key == "v1":
            sigs.append(value)
    if ts is None or not sigs or not ts.isdigit():
        return False
    expected = _hmac_hex(secret, ts.encode() + b"." + raw_body)
    if not any(hmac.compare_digest(expected, s) for s in sigs):
        return False
    now = int(time.time()) if now is None else now
    return abs(now - int(ts)) <= tolerance


def verify_razorpay_webhook(raw_body: bytes, signature: str, secret: str) -> bool:
    return hmac.compare_digest(_hmac_hex(secret, raw_body), signature)


def verify_razorpay_payment(order_id: str, payment_id: str, signature: str, key_secret: str) -> bool:
    # order_id must be the one YOUR server created and stored, not the one echoed by Checkout.
    return hmac.compare_digest(_hmac_hex(key_secret, f"{order_id}|{payment_id}".encode()), signature)


def verify_toyyibpay(status: str, order_id: str, refno: str, received_hash: str, user_secret: str) -> bool:
    expected = hashlib.md5((user_secret + status + order_id + refno + "ok").encode()).hexdigest()
    return hmac.compare_digest(expected, received_hash.lower())


def _env(name: str) -> str:
    val = os.environ.get(name)
    if not val:
        print(f"config error: set {name} in the environment", file=sys.stderr)
        sys.exit(2)
    return val


def selftest() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    sample = os.path.join(here, "..", "examples", "sample_event.json")
    with open(sample, "rb") as fh:
        body = fh.read()
    secret = "dummy_test_secret_not_real"
    now = 1_800_000_000
    results = []

    good = f"t={now},v1={_hmac_hex(secret, f'{now}.'.encode() + body)},v0=ignored,debug=x"
    results.append(("stripe valid", verify_stripe(body, good, secret, now=now), True))
    results.append(("stripe tampered body", verify_stripe(body + b" ", good, secret, now=now), False))
    results.append(("stripe stale (replay)", verify_stripe(body, good, secret, now=now + 301), False))
    results.append(("stripe v0 only", verify_stripe(body, f"t={now},v0=abc", secret, now=now), False))

    rz = _hmac_hex(secret, body)
    results.append(("razorpay webhook valid", verify_razorpay_webhook(body, rz, secret), True))
    results.append(("razorpay webhook wrong secret", verify_razorpay_webhook(body, rz, "other"), False))

    ps = _hmac_hex(secret, b"order_TEST123|pay_TEST456")
    results.append(("razorpay payment valid", verify_razorpay_payment("order_TEST123", "pay_TEST456", ps, secret), True))
    results.append(("razorpay payment swapped order", verify_razorpay_payment("order_OTHER", "pay_TEST456", ps, secret), False))

    th = hashlib.md5((secret + "1" + "INV-1" + "TP-REF" + "ok").encode()).hexdigest()
    results.append(("toyyibpay valid", verify_toyyibpay("1", "INV-1", "TP-REF", th, secret), True))
    results.append(("toyyibpay status forged", verify_toyyibpay("3", "INV-1", "TP-REF", th, secret), False))

    failed = 0
    for name, got, want in results:
        ok = got == want
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}: got={got} want={want}")
    print(f"{len(results) - failed}/{len(results)} checks passed")
    return 0 if failed == 0 else 1


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    s = sub.add_parser("stripe"); s.add_argument("--body", required=True); s.add_argument("--header", required=True)
    s.add_argument("--tolerance", type=int, default=300)
    rw = sub.add_parser("razorpay-webhook"); rw.add_argument("--body", required=True); rw.add_argument("--signature", required=True)
    rp = sub.add_parser("razorpay-payment")
    for a in ("--order-id", "--payment-id", "--signature"):
        rp.add_argument(a, required=True)
    tp = sub.add_parser("toyyibpay")
    for a in ("--status", "--order-id", "--refno", "--hash"):
        tp.add_argument(a, required=True)
    args = p.parse_args()

    if args.cmd == "selftest":
        return selftest()
    if args.cmd == "stripe":
        with open(args.body, "rb") as fh:
            ok = verify_stripe(fh.read(), args.header, _env("STRIPE_WEBHOOK_SECRET"), args.tolerance)
    elif args.cmd == "razorpay-webhook":
        with open(args.body, "rb") as fh:
            ok = verify_razorpay_webhook(fh.read(), args.signature, _env("RAZORPAY_WEBHOOK_SECRET"))
    elif args.cmd == "razorpay-payment":
        ok = verify_razorpay_payment(args.order_id, args.payment_id, args.signature, _env("RAZORPAY_KEY_SECRET"))
    else:
        ok = verify_toyyibpay(args.status, args.order_id, args.refno, args.hash, _env("TOYYIBPAY_USER_SECRET_KEY"))
    print("VALID" if ok else "INVALID")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
