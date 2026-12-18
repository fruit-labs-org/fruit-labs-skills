# Sources (checked 2026-12-18)

## Stripe
- Webhooks (Stripe-Signature, manual verification, tolerance, retries, ordering, duplicates): https://docs.stripe.com/webhooks
- Idempotent requests (Idempotency-Key, 255 chars, 24 h): https://docs.stripe.com/api/idempotent_requests
- Testing (test cards, no real cards in live mode): https://docs.stripe.com/testing
- Integration security guide (PCI, TLS, CSP origins): https://docs.stripe.com/security/guide

## Razorpay
- Validate and test webhooks (X-Razorpay-Signature, x-razorpay-event-id): https://razorpay.com/docs/webhooks/validate-test/
- Standard Checkout integration steps (Orders API, payment signature, capture): https://razorpay.com/docs/payments/payment-gateway/web-integration/standard/integration-steps/

## PayPal
- Webhooks (self-verification, postback, retries 25 times over 3 days): https://developer.paypal.com/api/rest/webhooks/rest/
- Webhooks API v1 (verify-webhook-signature, verification_status SUCCESS|FAILURE): https://developer.paypal.com/docs/api/webhooks/v1/

## ToyyibPay
- API reference (createBill, callback fields and MD5 hash, getBillTransactions, dev sandbox): https://toyyibpay.com/apireference/

## PCI DSS
- PCI SSC blog, FAQ clarifies new SAQ A eligibility criteria: https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants
- PCI SSC FAQ 1588: https://www.pcisecuritystandards.org/faqs/1588/
- PCI SSC document library (SAQ A, A-EP, D for v4.0.1): https://www.pcisecuritystandards.org/document_library/

## Unverified / omitted
- RBI (India) and BNM (Malaysia) card and recurring rules: not verified here, so check gateway docs and get professional review.
- Razorpay and ToyyibPay webhook retry schedules: not stated on the pages checked.
- SAQ A-EP criteria wording: taken from the general PCI SAQ structure, so confirm against the SAQ A-EP document in the library above.
