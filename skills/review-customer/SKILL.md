---
name: review-customer
description: Prepare a one-page account review of a Solvimon customer, covering contract terms and notice deadline, revenue trend, usage and credit burn, unpaid invoices, open quotes, and what to raise. Use when the user prepares for a renewal, QBR or customer call, asks how an account is doing, whether a customer is at risk or ready to expand, or which contracts are coming up for renewal. For a single fact, such as an open invoice or a credit balance, use customer-billing or usage-and-credits.
---

# Review a customer

The user's own instructions come first. This workflow only reads.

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
Check `parent_customer_ids`: a parent may hold the contract while its children hold the usage. Say which you reviewed.

## 2. Gather

Run what applies. When a call fails or is refused, carry on and list it under "Not checked".

**Contract**
- `get_subscriptions {"action":"list","resource_type":"pricing_plan_subscriptions","type":"BILLING","filter":{"customer_id":"cust_...","status":"ACTIVE"}}`
- `get_subscriptions action=get` on each `ppsu_`: initial and renewal term, auto-renewal, notice period and
  `notice_deadline_at`. A field in `fields_not_set` is not set; say that rather than guessing.
- `get_subscriptions action=get resource_type=pricing_plan_schedules` on the current `ppsc_`: `override_summary` shows
  negotiated prices, `granted_entitlements` what they have.

**Money**
- Revenue: `analytics` with `"customer_id":"cust_..."`, per month for the last 12 months, following the steps in the
  revenue-and-exports skill.
- Unpaid: `get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"customer_id","value":"cust_..."},{"name":"paid","value":"false"},{"name":"status","value":"FINAL"}]}}`.
  Overdue means the due date has passed, not that it is unpaid.
- Failed collections: `get_payments {"action":"list","resource_type":"payment_requests","filter":{"customer_id":"cust_...","status":"FAILED"}}`

**Usage and credits**
- `get_usage_limits {"action":"get","resource_type":"status","filter":{"customer_id":"cust_..."}}`
- `get_wallets_credits {"action":"customer_balances","resource_type":"wallets","customer_id":"cust_..."}`. Quote
  `open_balance`.

**In progress**
- `get_quotes {"action":"list","resource_type":"quotes","customer_id":"cust_..."}`

## 3. Judge, with evidence

| Signal | What to look for |
|---|---|
| Renewal timing | Notice deadline or term end within 90 days. A passed deadline changes the conversation: say so first. |
| Shrinking | Usage revenue down two months in a row, or seats or products removed |
| Growing | Over 80% of a limit, credits used up early, steady rise in usage |
| Credits stranded | A large balance that expires before the term ends |
| Payment trouble | Overdue invoices or failed payments, with the amount and age |
| Price gap | Prices well under the plan's list price |

These thresholds are starting points, not Solvimon rules; use the user's own when they give them. A falling month can be
incomplete billing, so check that the latest invoices are FINAL before calling it a decline. Call something a risk only
with the figure behind it, and don't guess at reasons the data can't show.

## 4. Present

One page, in this order:

1. **Bottom line**: one or two sentences, with the date that matters most
2. **Contract**: plan, start, end, notice deadline, auto-renewal
3. **Numbers**: revenue over 12 months, unpaid and overdue, limit or credit position
4. **What stands out**: at most four points, each with its figure
5. **To raise in the call**: at most three suggestions, marked as suggestions
6. **Not checked**: what failed, was refused or was cut off by paging

Revenue from analytics is invoiced revenue; say so. Never add up different currencies. Link records with their
`desk_url`. Mark anything internal, such as a price gap or payment risk, if the user might share the page with the
customer.

## 5. What next

- A move to another plan: preview it with `get_invoices {"action":"change_plan_preview","resource_type":"invoices","body":{"pricing_plan_subscription_id":"ppsu_...","pricing_plan_id":"ppla_..."}}`.
  It changes nothing.
- A renewal or expansion quote: use draft-quote with the running subscription, never a separate new quote.

## Several customers at once

For "which contracts renew this quarter", list ACTIVE BILLING subscriptions and page through all of them, read each
one's `notice_deadline_at` and term, and return a table sorted by deadline. For a long list, agree a limit first and say
how many you read. Review single accounts in depth only when asked.
