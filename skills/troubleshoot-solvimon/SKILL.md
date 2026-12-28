---
name: troubleshoot-solvimon
description: Find out why something in Solvimon isn't working, such as webhooks not arriving, usage events not billed, API errors, invoices not reaching the accounting system, e-invoices or emails failing, payments not collected, or an invoice stuck in draft, and give the fix or a ready support message. Use when the user reports an error, a failed sync, missing data or a delivery problem, or pastes a Solvimon error code. To explain the amount on an invoice that is working as intended, use explain-invoice.
---

# Troubleshoot Solvimon

Find the cause before suggesting a fix. Finding it only reads. Never change anything in live from here.

## Before you start

Use the platform and environment settled in this conversation. When they aren't settled, ask whether the problem is in
live or test, then call `get_solvimon_account` once on that server: `solvimon` is live, `solvimon-test` is the sandbox.
Both have tools with the same names, so keep every call on the server you chose. When it isn't connected, say so; never
fall back to the other one. If the call lists several platforms, ask which one and pass its id as `platform_id` on every
call. Ids never carry over between live and test.

Settle the environment here even for a quick question: a test key, id or webhook used against live (or the other way
round) is a common cause by itself.

## 1. Pin down the symptom

You need what should have happened, what happened, one concrete example (an id, reference or error) and when. Ask for
whichever is missing, in one question. When the user pastes an error, start from its exact code. If they paste an API
key or token, don't repeat it; tell them to replace it.

## 2. Check the likely place

| Symptom | Read first | Then |
|---|---|---|
| Webhooks not arriving | `get_webhooks {"action":"list","resource_type":"webhooks"}`: `active`, `disabled_reason`, `included_actions` | `get_webhooks {"action":"list","resource_type":"webhook_events","filter":{"webhook_id":"webh_...","status":"FAILED"}}`: `status_code`, `failure_data.error` |
| Event accepted but not billed | `get_metering {"action":"get","resource_type":"event_trace","id":"<event id or reference>"}` | The event itself: its `processed_details`, customer, meter and timestamp |
| Uploaded usage file failed | `get_metering {"action":"list","resource_type":"files"}` | `get_metering {"action":"list","resource_type":"file_lines","filter":{"file_id":"..."}}` |
| Usage or amounts look stale | `get_settings {"section":"processing_status"}` | `get_operations {"action":"list","resource_type":"reprocesses"}` |
| Invoices not in the ERP, tax missing, e-invoice not sent | `get_integrations {"action":"list"}`: status ERROR and its `message` | `get_billing_run {"detail":"erp"}`, or `e_invoices` |
| Invoice email or reminder missing | `get_workflows` executions for that `invoice_id` | Whether an ACTIVE workflow covers it. DRAFT workflows never run |
| Payment not collected | `get_payments {"action":"list","resource_type":"payment_requests","filter":{"customer_id":"cust_...","status":"FAILED"}}` | `get_payments` payments for the invoice: `result_details`. Then whether a payment method is ACTIVE |
| Invoice stuck in DRAFT | The invoice: `on_hold`, and when its period ended | The normal grace period. `get_billing_run {"detail":"stale_drafts"}` |
| It worked until recently | `get_audit_records {"action":"list","filter":{"target_id":"...","created_from":"...","created_to":"..."}}` | Changes by a named user just before it broke |

Check whether it affects one record or all of them. One record points to its data; all of them point to an integration,
a permission or the platform.

## 3. Known causes

- **Webhooks**: Solvimon needs a quick 2XX answer. One failing delivery holds back the ones after it, so fix
  the first failure. After repeated failures the webhook is disabled and has to be switched on
  again. The current time limit and retry schedule are on the Webhooks page below.
- **401**: a test key on live or the reverse, a missing `X-API-KEY` header, or a revoked key.
- **404 `RESOURCE_NOT_FOUND`**: an id from the other environment, a reference with different capitals, or a record in
  DRAFT, which some endpoints don't return.
- **Duplicate events**: a repeated `reference` is accepted with a success code but only the first is billed. That is
  intended.
- **Event not matched**: no active subscription at that timestamp, the wrong meter, or an unknown customer reference.
- **Invoice in DRAFT**: normal for some hours after the period ends (`get_settings {"section":"invoice"}` shows the grace period). An invoice on hold stays there until
  released.

For an error not listed, look it up with `search_docs` before explaining it. Never explain an error code from memory.

## 4. Answer

1. **Cause**: one sentence, and whether it is confirmed by the data or the most likely explanation
2. **Evidence**: the field or message that shows it
3. **Fix**: numbered steps, and who does each one (the user's developer, Solvimon Desk, the other system)
4. **How to check it worked**

Don't call a check fine when it couldn't be read. Webhook payloads and error details can hold customer data: quote only
the part that matters.

Fixing usually happens in Solvimon Desk or the user's own code. In the test environment, `write_webhook` and
`write_metering` can change the setup; do that only when the user asks.

## 5. When it needs Solvimon support

When the data shows no cause, stop and write a message for Solvimon support, ready to send. The user can post it in
their company's Solvimon support channel in Slack, or open **Need help?** in Solvimon Desk. Include:

- Environment and platform
- What was expected and what happened, with the time and time zone
- The ids or references involved
- For an API call: the method, the endpoint, the body without keys, and the `X-REQUEST-ID` response header
- What was already checked

Don't send it yourself.

Documentation: [Troubleshooting](https://docs.solvimon.com/platform-guides/for-developers/troubleshooting) ·
[Errors](https://docs.solvimon.com/platform-guides/for-developers/errors) ·
[Webhooks](https://docs.solvimon.com/platform-guides/for-developers/webhooks) ·
[Unbilled usage](https://docs.solvimon.com/platform-guides/meter-and-event-design/unmatched-events)
