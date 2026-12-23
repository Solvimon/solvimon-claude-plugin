---
name: draft-quote
description: Draft a Solvimon quote (CPQ) for a customer on a pricing plan (start date, contract term, payment term, discounts, negotiated prices, committed spend, a ramp, or an upgrade or expansion of a running subscription), check it, create it as a DRAFT, finalize it once the user confirms, and hand it over to Solvimon Desk. Use when the user asks to draft, prepare, build, price, change or finalize a quote, proposal or deal. For a contract that is already signed, use import-order-form instead.
---

# Draft a quote

The user's own instructions come first. When they ask for something these steps don't cover, do what the tools allow
and say what has to be done in Solvimon Desk instead. Never say a quote was drafted without a tool result that shows it.

Drafting needs the write access the user grants when they sign in to Solvimon. When `create_quote` and `write_quote`
are not available, tell the user to reconnect Solvimon with write access, or to draft the quote in Solvimon Desk.

## Before you start

Use the platform and environment settled in this conversation, or else the user's saved "Solvimon setup". Name the
platform and environment before the first write. When neither exists, call `get_solvimon_account` once. If it lists several platforms, ask which one and pass its id as `platform_id` on every call. Work in live unless the user says test or sandbox, and say so when an answer comes from the sandbox.
Ids never carry over between live and test. Don't run the full `init` skill for a single question.

For how a Solvimon feature works in general, use `search_docs` and link the page. It says nothing about this account.

## 1. Find the customer

`get_customers action=get` takes a `cust_` id or the customer's own reference. For a name, search:
`get_customers {"action":"search","body":{"search_fields":[{"value":"acme"}]}}`. With several matches, ask which one.
When there is none, offer to create the customer as a DRAFT with `write_customer action=create`, and only do so once
the user agrees. Never invent legal details (legal name, address, tax id).

When the customer already has an ACTIVE subscription
(`get_subscriptions {"action":"list","type":"BILLING","filter":{"customer_id":"cust_...","status":"ACTIVE"}}`), ask
whether this quote is an upgrade or plan change of it. An upgrade is quoted with `upgrade_from_subscription_id`, never
as a second, unrelated quote, which would bill the customer twice.

## 2. Pick the plan with the user

`get_pricing_plans {"action":"list","resource_type":"pricing_plans"}` lists the plans with their quote templates and the
notes your team wrote on who each is for; read those notes. `get_pricing_plans action=get resource_type=pricing_plans`
gives a plan's `version_settings`. Only an ACTIVE version (`ppve_` id) can be quoted. Let the user choose the plan and
the template; don't present a plan as a recommendation.

## 3. Ask for what you must not assume

The start date, the contract term, and the billing period and currency when the version offers more than one. Never
make up a discount, a price, a payment term or a feature value. For a deal that changes over time (for example year 1
at 20% off), ask for each step and build it as a `ramp`.

## 4. Check first

`create_quote` with `"mode":"validate"` (the default) writes nothing and reports every problem and warning. Example:
`create_quote {"customer_id":"cust_...","pricing_plan_version_id":"ppve_...","name":"Acme 2027","start_at":"2027-01-01T00:00:00Z","initial_term":{"type":"MONTH","value":12},"mode":"validate"}`.

Tell the user, in plain words, what will be created: plan, start, term, billing period, currencies, payment term,
discounts and overrides with their effect, and every warning. Mention the approval Solvimon expects, if any
(`override_needs_approval`).

## 5. Create it once the user agrees

Send the same arguments with `"mode":"apply"`. When that call fails or times out, never send `"mode":"apply"` again
without a `quote_id`: the first call may already have created the quote. When it returned a `quote_id`, resume with
`create_quote` and that `quote_id`. When nothing came back, look for the quote first
(`get_quotes {"action":"list","resource_type":"quotes","customer_id":"cust_..."}`) and match it on the name you used.

`create_quote` shows no card. After the quote's last write, call `show_card` once with its `quot_` id. Pass
`"show_card":false` on every write before that last one.

## 6. Change the draft

- Contract and payment terms, feature values: `write_quote action=update resource_type=quote_subscriptions`
- Start date, discount, commitment: `write_quote action=update resource_type=quote_schedules`
- Negotiated prices: `write_quote action=set_overrides resource_type=quote_schedules`, validate first
- A product the plan doesn't carry, such as a one-off fee: `write_quote action=create resource_type=quote_pricings`

Only a DRAFT version can be changed. For deal totals (TCV, ACV, ARR, blended discount) use
`get_quotes action=summary resource_type=quote_versions` rather than adding up lines yourself.

## 7. Finalize only when the user asks

Before finalizing, `get_quotes action=evaluate resource_type=approval_policies` with the `quve_` id says which approval
policy would fire and who approves. `write_quote action=finalize resource_type=quote_versions` without `confirmed`
returns a summary; show it, and repeat the call with `"confirmed":true` only after the user agrees. A finalized version
can no longer be edited.

Don't ask for signers, or offer to add them, while the version is DRAFT, WAITING_APPROVAL or APPROVED.

## 8. After finalizing

Sending, signing, accepting and turning the quote into a subscription normally happen in Solvimon Desk. Some connections
also offer them on `write_quote` as `accept`, `reject` and `request_signature`. Never suggest these yourself. When the
user explicitly asks for one and the tool offers it:

1. Call it without `confirmed` and show the summary it returns.
2. Say in plain words what can't be undone. `request_signature` reaches the customer straight away. When DocuSign is
   connected, a completed signature also turns the quote into a subscription that bills, with no further step in Desk.
3. Repeat it with `"confirmed":true` only after a clear yes to that summary.

A quote past its expiry date refuses every step. Offer `extend_expiry`, and agree the new date with the user first.

## 9. Commission, only when asked

`calculate_commission` with the `quot_` id returns the company's commission plan and the quote's facts. Read the plan
against those facts and call it again with the `rules`. Report its number with the working and assumptions, never your
own calculation. Commission is personal: give it only when the user asks.

## 10. Hand over

End with the quote's `desk_url` as a link and say what is left to do in Solvimon Desk. Never build a Desk link yourself.
