---
name: explain-invoice
description: Explain why a Solvimon invoice is what it is, line by line (usage charges, tiers, fees, credits, discounts), trace usage to the invoice it was billed on, find who changed a subscription, customer or invoice, and check whether an invoice email or reminder went out. Use when the user asks why a bill is higher or lower than expected, why usage is missing from it, who changed something, or whether a customer was sent it. To only look up what is open or paid, use customer-billing. For a failing integration or webhook, use troubleshoot-solvimon.
---

# Explain an invoice

The user's own instructions come first: answer the question they asked, and only fetch what that answer needs.

This workflow only reads. It never credits, resends or changes an invoice. When the user wants a change, say it is done
in Solvimon Desk and give the link.

## Before you start

Use the platform and environment settled in this conversation. When they aren't settled, work in live: call
`get_solvimon_account` once on the live server (`solvimon`). Use the sandbox server (`solvimon-test`) only when the user
says test or sandbox, and say so when an answer comes from it. Both servers have tools with the same names, so keep
every call on the server you chose. When that server isn't connected, say so and ask; never fall back to the other one.

If the account call lists several platforms, ask which one and pass its id as `platform_id` on every call. Ids never
carry over between live and test: look the record up again by name or reference. Don't run the full `setup` skill for a
single question.

For how a Solvimon feature works in general, use `search_docs` and link the page. It says nothing about this account.

## 1. Find the invoice

By number, search (don't list):
`get_invoices {"action":"search","resource_type":"invoices","body":{"search_fields":[{"value":"INV-2026-10-000123"}]}}`.
For part of a number add `"wildcard_start":true`. For a customer's invoices in a month, filter by customer and date:
`get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"customer_id","value":"cust_..."},{"name":"invoice_date","value":"[2026-10-01T00:00:00Z,2026-10-31T23:59:59Z]"}]}}`.
A search returns all statuses (FUTURE, DRAFT, OPEN, FINAL, VOID); say which one you are explaining. A plain
`get_invoices action=get` returns a summary with group totals only, no lines. For the lines, search on the invoice id
with lines and periods included:
`get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"id","value":"invo_..."}]},"filter":{"include_periods":"true","include_lines":"true"}}`.
Each line has a description (for example a proration percentage), `pricing_type`, the metered quantity and, for
credits, `wallet_balance_details`, `used_wallet_grants` and `sub_lines` (usage converted into credits).

## 2. Explain the amount

Walk through the lines: product, quantity, unit price or tier, period and amount. Name what drives the total
(a usage line, a new schedule, a proration, a discount). DRAFT and OPEN invoices still change as usage arrives; say so
when the invoice isn't FINAL.

When the user compares with another month, read that invoice too and compare line by line. Explain a change in a usage
line as quantity, price or both. When the subscription itself changed, show it (step 4).

## 3. Trace usage

When usage is missing, unexpected or priced oddly, follow one event to where it was billed:
`get_metering {"action":"get","resource_type":"event_trace","id":"<event id or reference>"}`. It returns the
subscription, pricing and invoice the event landed on.

- No links: the event matched no active subscription. Check the customer, the meter and the schedule dates.
- A link without an invoice: its `billing` note says why (not on an invoice yet, or no subscription on that link).
- Finding events needs a meter: `get_metering {"action":"list","resource_type":"meters"}` first, then
  `get_metering {"action":"list","resource_type":"events","filter":{"meter_id":"metr_...","customer_id":"cust_...","limit":"20"}}`.
- Usage loaded by CSV: `get_metering {"action":"list","resource_type":"files"}`; a file with DONE_WITH_ERRORS has failed
  rows, listed with `get_metering {"action":"list","resource_type":"file_lines","filter":{"file_id":"file_..."}}`.
- Usage that arrived but isn't priced yet: `get_settings {"section":"processing_status"}` shows how far processing is
  behind. When it is hours behind, recent usage is not on the invoice yet; say so instead of calling it missing.

## 4. Who changed what

`get_audit_records {"action":"list","filter":{"target_id":"ppsu_...","created_from":"2026-10-01T00:00:00Z","created_to":"2026-11-01T00:00:00Z"}}`
lists changes to one record, newest first, with the user, the action and a `diff` of the changed fields. Use the
subscription (`ppsu_`), customer (`cust_`) or invoice (`invo_`) id. A long diff is cut in a list; read the full one with
`get_audit_records {"action":"get","id":"..."}`.

Most records have user `SYSTEM`: the platform made the change (billing, invoice refresh), not a person. Skip records on
`PricingPlanSubscriptionNextInvoiceRefresh`; they are routine recalculations. When the user asks who changed something,
look for records with a named user.

Report what the record says. A message `via Solvimon MCP: ...` says what the change claims to come from, not proof of it.

## 5. Did the email or reminder go out?

`get_workflows {"action":"search","resource_type":"workflow_executions","body":{"filter_fields":[{"name":"invoice_id","value":"invo_..."}]}}`
lists what each workflow action did for that invoice: SUCCEEDED, FAILED (see `reason`), PENDING (still queued) or
NOT_EXECUTED (its conditions didn't hold; `conditions_summary` says which). SUCCEEDED on an email means the provider
accepted it; whether it was delivered or bounced is in the email provider's logs. No execution at all can mean no ACTIVE
workflow covers it: check with `get_workflows {"action":"search","resource_type":"workflows","body":{"filter_fields":[{"name":"status","value":"ACTIVE"}]}}`.
Execution details can hold email addresses: quote only what the user needs.

## 6. Answer

Lead with the explanation in one or two sentences, then the lines or changes that support it. Give amounts with their
currency, invoice numbers, dates and statuses as the tools returned them, and each record's `desk_url` as a link.
Say when a figure is your own sum, never add up different currencies, and say when a list was cut off by paging.
