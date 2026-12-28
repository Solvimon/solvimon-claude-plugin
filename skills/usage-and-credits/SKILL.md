---
name: usage-and-credits
description: Check a Solvimon customer's metered usage against their usage limits, their prepaid credit or wallet balance, the grants behind it and whether auto top-up will fire. Use when the user asks whether a customer is near or over a cap, which customers crossed a threshold or run low on credits, how many credits are left, why credits dropped or expired, or whether a wallet will top up.
---

# Check usage and credits

The user's own instructions come first: answer the question they asked, and only fetch what that answer needs.

This workflow only reads. It never changes a limit, grants credits or tops up a wallet. When the user wants a change
(raise a limit, give goodwill credits, fix an auto top-up), say it is done in Solvimon Desk and give the link.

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
When `found` is false, say so; don't guess another customer.

## 2. Usage against limits

`get_usage_limits {"action":"get","resource_type":"status","filter":{"customer_id":"cust_..."}}` returns this billing
period's consumption per metric: limit, consumed and percentage, most pressing first, with `over_limit` true from 100%.
An empty `data` list means the customer has no usage limit set, not that they used nothing; say so.
For a customer with child accounts (a platform and its end users) add `"include_children":"true"`; the answer is grouped
per child.

Say plainly that usage limits are **soft caps**: Solvimon tracks them but never blocks usage or invoicing. Whether the
customer's product stops at the cap is up to their own application.

- The configured limits, including DRAFT or ARCHIVED ones that don't count:
  `get_usage_limits {"action":"list","resource_type":"limits","filter":{"customer_id":"cust_..."}}`. Only ACTIVE limits
  are tracked.
- A CHILDREN limit on a parent is the default for every child; a child's own SELF limit overrides it.
- Whether a threshold alert was sent: alerts on usage limits are USAGE workflows. Find the execution with
  `get_workflows {"action":"search","resource_type":"workflow_executions","body":{"filter_fields":[{"name":"customer_id","value":"cust_..."}]}}`
  and read its status. A DRAFT workflow never fires, so don't call it an alert the customer has set up.

## 3. Credit balance

`get_wallets_credits {"action":"customer_balances","resource_type":"wallets","customer_id":"cust_..."}` returns every
wallet of the customer at once.

- Quote **`open_balance`** as the credits remaining. It subtracts usage that is metered but not invoiced yet
  (`reserved_balance`). `balance` is the accounting figure; use it only when the user asks for that.
- `upcoming_balance` is credits from grants that haven't started yet (SCHEDULED, for example next month's
  allowance). They are not spendable until their start date; don't add them to what is left now.
- `over_granted` above 0 means more was granted than the periods were entitled to. Point it out.
- For a balance on a past date, add `"balance_at":"2026-10-31"` (not a future date).
- `charge_on_demand_pricing_items` are the top-up packs that can refill a wallet. Buying one is done in Solvimon Desk.

## 4. Why credits dropped

`get_wallets_credits {"action":"list","resource_type":"wallet_grants","filter":{"wallet_id":"wall_..."}}` lists the
grants behind a wallet, newest first, with amount, start and expiry, what was paid, its `status` (ACTIVE, SCHEDULED,
REVERTED) and the invoice it came from. Look for grants that expired or were reverted (`revert_reason`, for example
SUBSCRIPTION_CANCELLED or INVOICE_VOIDED). `active_now` only says a grant is within its dates and not reverted; it
doesn't say how much of it was used.

When the drop came from usage, the invoice line shows exactly what was spent. Read the invoice's lines with a search on
its id (a plain `get` returns a summary without lines):
`get_invoices {"action":"search","resource_type":"invoices","body":{"filter_fields":[{"name":"id","value":"invo_..."}]},"filter":{"include_periods":"true","include_lines":"true"}}`.
On a credits line, `details.wallet_balance_details` gives the credits used, left and available, `used_wallet_grants`
which grants they came from, and `sub_lines` the usage converted into credits (for example tokens at a rate per token).
For the current period, take `next_invoice.invoice_id` from
`get_subscriptions action=get resource_type=pricing_plan_subscriptions`.

## 5. Will it top up?

`get_wallets_credits {"action":"list","resource_type":"auto_top_up_configs","filter":{"wallet_id":"wall_..."}}`.
Only ACTIVE configs fire. When `threshold_matches_wallet` is false the threshold is in the wrong unit and the config will
**never** top up, though Solvimon accepted it: say so and quote `threshold_note`. Also check the payment method's status
in the result; a top-up on an inactive payment method fails.

When this call returns an error (on some platforms the endpoint answers 404), say auto top-up can't be read through
this connection and point to the wallet in Solvimon Desk. Never conclude from an error that no top-up is configured.

## 6. Across customers

For "which customers are running low on credits", use analytics instead of reading wallets one by one: the
"Credit balance" dataset (see `analytics action=list_datasets`) has the balance, credits used and credits expiring
next per customer and wallet. Follow the steps in the revenue-and-exports skill for how to query it.

## 7. Answer

Lead with the answer: how close to the cap, or how many credits remain. Give quantities with their unit or currency as
the tools returned them, dates of expiry, and each record's `desk_url` as a link. When a scan or list was cut off
(`customer_filter`, paging), say it is partial. Never add up credits of different credit types or amounts in different
currencies.
