# Usage events

Usage events are the raw input for usage-based billing. Send one event per billable action. Solvimon adds them up per
billing period with the meter's calculation, so don't pre-aggregate.

## Request

`POST /v1/events/ingest` sends one event. `POST /v1/events/ingest-list` sends a batch, up to the size on the
rate limits page. The API
key goes in the `X-API-KEY` header.

```json
{
  "reference": "evt_00124578951",
  "meter_reference": "api-calls",
  "customer_reference": "acme-corp",
  "timestamp": "2026-10-06T10:50:00+02:00",
  "meter_properties": [{ "reference": "region", "value": "EU" }],
  "meter_values": [{ "reference": "calls", "number": "1" }]
}
```

| Field | Purpose |
|---|---|
| `reference` | Required. Your unique id for the event. Decides what counts as a duplicate. |
| `customer_reference` or `customer_id` | Whose usage it is |
| `meter_reference` or `meter_id` | Which meter it feeds |
| `timestamp` | When the usage happened, ISO 8601. Decides the billing period. |
| `meter_properties[]` | Dimensions used for pricing or filtering. Include every active one. |
| `meter_values[]` | The quantity, as a `number` and/or a monetary `amount` |
| `pricing_plan_subscription_reference` | Only when one customer has several subscriptions on the same meter |

## Delivery that doesn't lose or double usage

1. Create the `reference` when the usage happens and store it with the event. Never create a new one on a retry: that
   bills the customer twice.
2. Store the event locally before sending. Mark it delivered only after a `201`.
3. On `429`, wait for `Retry-After`, then send the same event again. On a 5xx or a timeout, back off exponentially.
4. Log the `X-REQUEST-ID` response header on every error.
5. Send outside the user's request path, for example from a queue, so billing can't slow down the product.
6. Alert on events that stay undelivered. Usage that arrives after the invoice is final is not on that invoice.

Live and test have separate limits per platform, and each event in a batch counts. Read the current figures on the
[rate limits page](https://docs.solvimon.com/platform-guides/for-developers/rate-limits).

## What a success response doesn't tell you

- **Duplicates also get a `201`.** They are flagged DUPLICATE later, and only the first is billed.
- **Accepted isn't billed.** Matching happens afterwards. Trace an event with `get_metering` `event_trace`, or
  `GET /v1/events/{id}/event_trace`.
- **Unmatched events** are kept. Subscribe a webhook to `METER_DATA.NOT_MATCHED` to hear about them.

## Checking and correcting

- Price an event without storing it: `POST /v1/events/calculate`, or `get_metering` with `action=calculate_cost`.
- Wrong meter setup: fix it and reprocess with `POST /v1/reprocess`. The events don't need sending again.
- Wrong event: mark it deleted with `POST /v1/events/delete`.

Documentation: [Event ingestion API](https://docs.solvimon.com/platform-guides/meter-and-event-design/usage-events/event-ingestion-api) ·
[Rate limits](https://docs.solvimon.com/platform-guides/for-developers/rate-limits) ·
[Unbilled usage](https://docs.solvimon.com/platform-guides/meter-and-event-design/unmatched-events)
