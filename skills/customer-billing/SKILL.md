---
name: customer-billing
description: Look up what a Solvimon customer owes, was invoiced, paid or is subscribed to (open, overdue, paid and upcoming invoices, payments, and subscriptions with plan, status and next invoice). Use when the user asks for a customer's balance, invoices, payments or subscription, or which invoices are overdue. For why an amount is what it is, use explain-invoice. For a full account or renewal briefing, use review-customer.
---

# Look up a customer's billing

The user's own instructions come first: answer the question they asked, and only fetch what that answer needs.

This workflow only reads. It never changes a customer, invoice or subscription. When the user wants a change (crediting
an invoice, cancelling a subscription), say it is done in Solvimon Desk and give the link.

## Before you start

Use the platform and environment settled in this conversation. When they aren't settled, work in live: call
`get_solvimon_account` once on the live server (`solvimon`). Use the sandbox server (`solvimon-test`) only when the user
says test or sandbox, and say so when an answer comes from it. Both servers have tools with the same names, so keep
every call on the server you chose. When that server isn't connected, say so and ask; never fall back to the other one.

If the account call lists several platforms, ask which one and pass its id as `platform_id` on every call. Ids never
carry over between live and test: look the record up again by name or reference. Don't run the full `setup` skill for a
single question.

For how a Solvimon feature works in general, use `search_docs` and link the page. It says nothing about this account.

## 1. Find the customer

`get_customers action=get` takes a `cust_` id or the customer's own reference. For a name, search:
`get_customers {"action":"search","body":{"search_fields":[{"value":"acme"}]}}`. With several matches, ask which one.
When `found` is false, say so; don't guess another customer. A get already shows the customer's card.

## 2. Subscriptions

`get_subscriptions {"action":"list","resource_type":"pricing_plan_subscriptions","type":"BILLING","filter":{"customer_id":"cust_..."}}`.
Always pass `"type":"BILLING"`: without it the list also holds quotes and templates, which don't bill. For one
subscription's plan, schedules, billing period and next invoice, use
`get_subscriptions action=get resource_type=pricing_plan_subscriptions` with its `ppsu_` id.

## 3. Invoices

`get_invoices {"action":"list","resource_type":"invoices","filter":{"customer_id":"cust_..."}}`.

Keep what is owed apart from what is still to come:

- **Unpaid**: FINAL invoices only.
  `get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"customer_id","value":"cust_..."},{"name":"paid","value":"false"},{"name":"status","value":"FINAL"}]}}`.
  An unpaid invoice is overdue only when its due date has passed.
- **Not final yet**: the same search with `{"name":"status","values":["DRAFT","OPEN","FUTURE"]}` and without `paid`. Run it
  only when the user asks what is coming. Show these separately, say the amounts can still change, and never count them as
  unpaid, owed or overdue.

PAID and UNPAID are not statuses; use the `paid` filter. A list or search returns headers only, and `get_invoices action=get` a summary with group
totals. For one invoice's lines, search on its id with lines included:
`get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"id","value":"invo_..."}]},"filter":{"include_periods":"true","include_lines":"true"}}`. A PDF link comes from
`get_invoices action=download_url resource_type=invoices`; a DRAFT or OPEN invoice's PDF is a provisional render, for
review only, never to send to the customer.

## 4. Payments

Why a payment didn't arrive:
`get_payments {"action":"list","resource_type":"payment_requests","filter":{"customer_id":"cust_...","status":"FAILED"}}`,
then `get_invoices action=payments resource_type=invoices` with the invoice's id for what was charged. Whether the
customer can be charged:
`get_payments {"action":"list","resource_type":"payment_methods","filter":{"customer_id":"cust_...","status":"ACTIVE"}}`.

## 5. What the next invoice will be

Read the subscription's `next_invoice.invoice_id` the same way (a search on its id with lines included).
`get_invoices action=preview resource_type=invoices` prices the plan as if it started now, so it is an estimate, not
the next invoice; call it a preview.

## 6. Answer

Give amounts with their currency, invoice numbers, dates and statuses as the tools returned them, and each record's
`desk_url` as a link. Say when a list was cut off by paging rather than presenting it as complete. Never present totals
the tools didn't return without saying they are your own sums, and never add up different currencies.
