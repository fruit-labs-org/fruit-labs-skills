#!/usr/bin/env python3
"""Stdlib-only check of a WhatsApp Cloud API webhook (Meta) signature.

Meta sends:  X-Hub-Signature-256: sha256=<hex HMAC-SHA256 of the raw POST body, key = app secret>
Verify against the RAW bytes you received, before any JSON parsing or re-serialising.

Usage:
  python3 verify_meta_signature.py selftest
  python3 verify_meta_signature.py --body FILE --header 'sha256=<hex>'
Secret comes from the WHATSAPP_APP_SECRET env var only. Exit 0 valid, 1 invalid, 2 config error.
Read-only: never writes or deletes files.
"""
import argparse
import hashlib
import hmac
import os
import sys


def verify(raw_body: bytes, header: str, app_secret: str) -> bool:
    prefix = "sha256="
    if not header or not header.startswith(prefix):
        return False
    expected = hmac.new(app_secret.encode(), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header[len(prefix):].strip().lower())


def verify_challenge(params: dict, verify_token: str):
    """GET handshake: return hub.challenge if mode/token match, else None (respond 403)."""
    if params.get("hub.mode") == "subscribe" and hmac.compare_digest(params.get("hub.verify_token", ""), verify_token):
        return params.get("hub.challenge")
    return None


def selftest() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "examples", "sample_inbound_message.json"), "rb") as fh:
        body = fh.read()
    secret = "dummy_app_secret_not_real"
    good = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    reserialised = body.replace(b": ", b":")  # simulates a framework that re-serialised the JSON
    cases = [
        ("valid raw body", verify(body, good, secret), True),
        ("re-serialised body fails", verify(reserialised, good, secret) if reserialised != body else False, False),
        ("missing prefix", verify(body, good[7:], secret), False),
        ("wrong secret", verify(body, good, "other"), False),
        ("handshake ok", verify_challenge({"hub.mode": "subscribe", "hub.verify_token": "tok", "hub.challenge": "123"}, "tok"), "123"),
        ("handshake bad token", verify_challenge({"hub.mode": "subscribe", "hub.verify_token": "x", "hub.challenge": "123"}, "tok"), None),
    ]
    failed = 0
    for name, got, want in cases:
        ok = got == want
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"{len(cases) - failed}/{len(cases)} checks passed")
    return 0 if not failed else 1


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        return selftest()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--body", required=True)
    p.add_argument("--header", required=True)
    a = p.parse_args()
    secret = os.environ.get("WHATSAPP_APP_SECRET")
    if not secret:
        print("config error: set WHATSAPP_APP_SECRET", file=sys.stderr)
        return 2
    with open(a.body, "rb") as fh:
        ok = verify(fh.read(), a.header, secret)
    print("VALID" if ok else "INVALID")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
