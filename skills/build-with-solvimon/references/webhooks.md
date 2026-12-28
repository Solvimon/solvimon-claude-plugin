# Webhooks

Use webhooks for anything that happens later or outside the app, such as an invoice becoming final, a payment or a
signed quote. Don't poll for these.

## Handler requirements

1. **Verify, store, answer 2XX, then process.** Solvimon waits only a few seconds. Slow work belongs in a queue.
2. **Expect repeats.** Delivery is at least once, so handling the same event twice must be harmless.
3. **Never leave one event failing.** A failed delivery holds back the ones after it. If an event can't be processed,
   store it, answer 2XX and raise an alert.
4. **Check `environment`** (`TEST` or `LIVE`) before acting on it.

Solvimon retries at growing intervals. After repeated failures it disables the webhook, and the notifications waiting for
it are skipped. Read the current schedule on the [webhooks page](https://docs.solvimon.com/platform-guides/for-developers/webhooks).

## Payload

`type` (for example `INVOICE.STATUS_TO_FINAL`), `created_at`, `environment`, `data` (the record after the change),
and optionally `previous_data`, `original_request_id` and `metadata`.

Event names must match exactly; there are no wildcards. With `get_webhooks {"action":"list","resource_type":"webhook_actions"}`
you see every name the platform accepts. When `included_actions` is set, `excluded_actions` is ignored.

## Verifying the signature

A webhook is signed once a secret exists, which is a separate API step after creating the webhook.

1. Read `X-PAYLOAD-SIGNATURE-TIMESTAMP` and `X-PAYLOAD-SIGNATURE`.
2. Reject a timestamp more than 5 minutes old.
3. Compute HMAC SHA-256 with the secret over the timestamp, a full stop (`.`) and the raw request body. Use the raw
   bytes, not parsed and re-written JSON.
4. Split the signature header on commas. There can be more than one `v1=...` value while a secret is being replaced.
   Accept when any matches, ignoring upper and lower case, with a constant-time comparison.

Test this against a real delivery from the sandbox before relying on it.

Documentation: [Webhooks](https://docs.solvimon.com/platform-guides/for-developers/webhooks) ·
[Event types](https://docs.solvimon.com/platform-guides/for-developers/webhook-event-types)
