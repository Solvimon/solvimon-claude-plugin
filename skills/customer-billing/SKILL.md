---
name: customer-billing
description: Look up a Solvimon customer's invoices (open, overdue, paid, upcoming), payments, accounts receivable and subscriptions (plan, status, billing period, next invoice). Use when the user asks what a customer owes, was invoiced, paid, is subscribed to or will be billed, or which invoices are overdue.
---

# Look up a customer's billing

The user's own instructions come first: answer the question they asked, and only fetch what that answer needs.

This workflow only reads. It never changes a customer, invoice or subscription. When the user wants a change (crediting
an invoice, cancelling a subscription), say it is done in Solvimon Desk and give the link.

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

`get_invoices {"action":"list","resource_type":"invoices","filter":{"customer_id":"cust_..."}}`. For unpaid ones, search:
`get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"customer_id","value":"cust_..."},{"name":"paid","value":"false"}]}}`.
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
