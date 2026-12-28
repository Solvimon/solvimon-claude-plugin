---
name: import-order-form
description: Turn a SIGNED order form or contract (a PDF the user shares) into a DRAFT Solvimon quote that matches it, reconciled line by line against Solvimon's own prices, terms and totals, with the contract's clauses as the quote text and the signed PDF attached. Use when the user shares a signed order form, signed contract or closed-won deal and wants it in Solvimon for quote-to-cash. For a quote that isn't signed yet, use draft-quote.
---

# Import a signed order form

The user's own instructions come first. The goal is a draft quote that says exactly what the signed document says, so
nothing is lost between contract and billing. Never say a quote was created without a tool result that shows it.

The import needs the write access the user grants when they sign in to Solvimon. When `import_order_form` is not
available, tell the user to reconnect Solvimon with write access, or to enter the quote in Solvimon Desk.

## Before you start

Use the platform and environment settled in this conversation. When they aren't settled, work in live: call
`get_solvimon_account` once on the live server (`solvimon`). Use the sandbox server (`solvimon-test`) only when the user
says test or sandbox, and say so when an answer comes from it. Both servers have tools with the same names, so keep
every call on the server you chose. When that server isn't connected, say so and ask; never fall back to the other one.

If the account call lists several platforms, ask which one and pass its id as `platform_id` on every call. Ids never
carry over between live and test: look the record up again by name or reference. Name the platform and environment
before the first write. Don't run the full `setup` skill for a single question.

For how a Solvimon feature works in general, use `search_docs` and link the page. It says nothing about this account.

## 1. Read the document yourself

Read the whole PDF and write down what it says, in its own words and numbers:

- Parties: the customer's legal name, registration number, tax id, address and invoice email; the supplier's name
- Term: start date, initial term, renewal term, auto-renewal, notice period, payment term in days, and any other terms
- Billing period and currency
- Every price line: description, amount or percentage, period (one-off, month, quarter, year), billed in advance or in
  arrears, included volume, and list price with discount where the document shows both
- Services and limits (for example "1 billing entity"), optional phases
- Every clause, with its number, heading and exact text
- Signature: date, envelope id and provider; totals the document states (first invoice, TCV)

If a required value is missing (legal name, start date, term, billing period, currency, at least one price line), ask
the user. Never fill a gap with a guess.

## 2. Find or create the customer

Search: `get_customers {"action":"search","body":{"search_fields":[{"value":"lighthouse"}]}}`. With several matches, ask
which one. When there is none, create it as a DRAFT with `write_customer action=create`, using only details from the
document, once the user agrees. A DRAFT customer gets the contract's legal details on import; any other customer is
only compared against them.

## 3. Pick the plan with the user

`get_pricing_plans {"action":"list","resource_type":"pricing_plans"}` lists plans with their quote templates and the
notes on who each is for. The plan version (or quote template) is never chosen for you: confirm it with the user. It
must offer the contract's currency and billing period.

## 4. Get the signed PDF to Solvimon

`import_order_form` attaches the signed PDF on apply, from a document that is already in Solvimon Desk. Ask the user
to upload the signed PDF to the customer in Solvimon Desk and give you its document id (it starts with `docu_`), then
pass `{"document_id":"docu_..."}`.

## 5. Validate and reconcile

Call `import_order_form` with `"mode":"validate"` (the default), the customer, the plan version, the document and the
`order_form` you wrote down. It writes nothing. Show the user the reconciliation as a table with each row's item, what
the contract says, what Solvimon says, and its status:

- `match`: the same
- `mismatch`: different; it blocks apply
- `set`: apply writes the contract's value (a DRAFT customer's detail)
- `not_storable`: Solvimon has no field for it (other terms, optional phases); list these so the user can
  record them elsewhere
- `on_apply`: checked once the quote exists (first invoice amount and date, TCV)

For each mismatch, find out which side is right. Fix what you read wrongly and validate again. Pass a row's id in
`accept_differences` only when the user explicitly accepts Solvimon's value.

## 6. Apply once the user agrees

Repeat the call with `"mode":"apply"`. It is one rollback: customer details, quote, prices, add-ons, feature values,
payment term, the quote text (the contract's clauses in its numbering and words) and the attached PDF all land together,
or nothing does. If an `on_apply` row differs and isn't accepted, apply rolls back and says why.

The quote is marked as not needing a signature: never send it for portal acceptance or signature, it is already signed.

## 7. Hand over

Call `show_card` once with the quote's `quot_` id. Give the `desk_url`, list the `not_storable` items, and follow the
result's `next_steps`: typically finalizing the quote and activating a DRAFT customer, both in Solvimon Desk.
