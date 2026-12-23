---
name: build-with-solvimon
description: Guide a developer building, changing or reviewing a Solvimon integration in code, including usage event ingestion, meters, customers and subscriptions through the API, checkout and customer portal, entitlement checks, webhooks, idempotency and going live. Use when the user writes or reviews code that calls the Solvimon API or SDK, asks how to add metering or billing to their app, or asks which endpoint to use. To decide how pricing should be structured, use design-pricing. To find out why something already built fails, use troubleshoot-solvimon.
---

# Build with Solvimon

Read the reference for the task before writing code or naming an endpoint or field. Don't work from memory.

## Before you start

Build against the test environment. When Solvimon is connected, `get_solvimon_account` must show a `base_url` with
`test.` in it before you create anything. Solvimon doesn't have to be connected to write code.

- Sandbox API: `https://test.api.solvimon.com/v1`. The live address and key are separate; take the live address from
  Solvimon Desk or the user.
- The key goes in the `X-API-KEY` header and is read from an environment variable on the server. Never put it in code,
  in browser code or in the chat. If the user pastes one, tell them to replace it.

When there is a project open, look at its language, framework, existing billing code and queue first, and follow its
conventions.

## 1. Route the task

| Building | Use | Read |
|---|---|---|
| Sending usage | `POST /v1/events/ingest` | [references/events.md](references/events.md) |
| Reacting to invoices, payments, quotes | Webhooks | [references/webhooks.md](references/webhooks.md) |
| Customers and subscriptions | `POST /v1/customers`, then `POST /v1/pricing-plan-subscriptions/init` | [references/api.md](references/api.md) |
| Self-serve signup | A hosted checkout link (`create_checkout_link` in test) or the SDK's checkout screen | [Frontend SDK](https://docs.solvimon.com/sdk/frontend-components/quickstart) |
| Invoices and payment methods inside the app | The SDK, `@solvimon/solvimon-web`, with a portal object the backend creates | [Using the SDKs](https://docs.solvimon.com/platform-guides/getting-started/onboarding-and-tutorials/using-solvimon-sdks) |
| Feature access and limits | `GET /v1/customers/{idOrReference}/entitlements` | [Entitlements](https://docs.solvimon.com/platform-guides/products-and-pricing/features-entitlements/entitlements) |
| Meters, products and plans | design-pricing first, then the API or the test server's tools | [references/api.md](references/api.md) |
| Statuses, types and id prefixes | | [references/lifecycles.md](references/lifecycles.md) |

For anything else, use `search_docs` or the index at https://docs.solvimon.com/llms.txt. Adding `.md` to a docs address
gives plain text.

## 2. Rules that prevent billing mistakes

- **Always create the event `reference` when the usage happens, and reuse it on every retry.** It is what stops double
  billing.
- **Never pre-aggregate usage.** Send one event per billable action. Pricing can then change without new code.
- **Never read a success response as billed.** Duplicates and unmatched events are accepted too.
- **Always send an `Idempotency-Key`** on other `POST` requests, and reuse it on a retry. Keys are kept for up to 48 hours.
- **Always use your own ids as `reference`** on customers, subscriptions and events. Solvimon ids differ between test
  and live; references can stay the same.
- **Never hardcode prices or limits in the app.** Prices belong in the plan. Read limits from entitlements.
- **Solvimon doesn't block usage.** Limits are soft. If the product must stop at a cap, the app has to do it.
- **Never edit an active plan, product or meter.** Create a new version and move subscriptions to it.
- **Never treat a final invoice as editable.** It is corrected with a credit note.
- **Always handle webhooks** when the app depends on an invoice, a payment or a subscription changing.
- **Remember that subscriptions and customers start in DRAFT.** Nothing bills until they are activated.

## 3. Prove it works

Before calling an integration done, run this in the sandbox and show the result:

- [ ] An event sent by the real code shows up and traces to the right customer and subscription
- [ ] The same event sent twice is billed once
- [ ] An event sent while the API is unreachable arrives later, once
- [ ] The invoice preview matches a total worked out by hand
- [ ] A webhook is verified, and a repeated one changes nothing
- [ ] No key appears in code, logs or the browser

Say which of these you ran and which you didn't.

## 4. Reviewing existing code

Check it against the rules in step 2. Report each problem with the file and line, what goes wrong for a customer or the
revenue, and the fix. Put double billing and lost usage first.

## 5. Going live

Live is a separate environment: new key, new address, new ids and its own webhooks and secrets. The catalog and plans
have to exist there too. Follow [Plan your go-live](https://docs.solvimon.com/platform-guides/getting-started/onboarding-and-tutorials/plan-your-go-live).
Never switch code to live without the user asking for it.
