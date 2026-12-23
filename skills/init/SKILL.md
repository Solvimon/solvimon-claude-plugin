---
name: init
description: Set up Solvimon for the person using it. Works out who they are (finance, sales, developer, or new to Solvimon), which Solvimon platform they work on, and whether to work in live or in the test sandbox, then suggests what to do first. Use when the user runs init, asks to set up, connect or get started with Solvimon, asks which platform or environment they are on, or wants to switch between platforms or between live and test. Not needed before a one-off question another Solvimon skill can answer.
---

# Set up Solvimon

Settle three things: who the user is, which platform they work on, and live or test. Read what you can, ask only what is
left, and finish with a short setup summary. This workflow only reads.

## 1. Look before asking

Take the role from what the user already said. "I'm building the integration" or an open code project means developer;
"month-end" means finance; "quote for Acme" means sales. Don't ask for something you already know.

Then see what is connected. The plugin has two servers with tools of the same names: `solvimon` is live and
`solvimon-test` is the sandbox. Call `get_solvimon_account` on each one that is signed in. Don't make the user sign in to
a server their work doesn't need.

| Result | Meaning |
|---|---|
| A list of platforms, each with an id, reference and environment | The sign-in covers several. Ask which one in step 3, then call again with its `platform_id`. |
| Billing entities and a `base_url` | One platform. A `base_url` with `test.` in the host is the sandbox; anything else is live. |
| `unreachable_platform` | That platform is gone or not on this environment. Offer the others it lists. |
| The tool is missing or asks for a sign-in | Not connected. Say which server to connect and carry on with the other one. |

Trust `base_url` over the server's name. If they disagree, stop and tell the user.

## 2. Who are you?

Ask only when the role isn't clear. Offer four choices:

1. **Finance or billing operations**: billing runs, invoices, revenue, collections
2. **Sales or deal desk**: quotes, order forms, renewals
3. **Developer**: metering, the API, webhooks, pricing setup
4. **New to Solvimon**: evaluating it, or moving from another billing system

Someone can be more than one. Take the role that fits today's task and say it can change. For 3 and 4, also ask which
billing or payment system they use now, if any.

## 3. Which platform?

Ask only when more than one is available. Show each platform's reference and environment, never only its id. Don't pick
one because it is listed first or its name looks right.

## 4. Live or test?

Recommend one with a reason, and let the user decide.

| The work | Recommend | Why |
|---|---|---|
| Questions about real customers, invoices, usage or revenue | Live | The sandbox doesn't hold that data |
| A quote for a real customer, or importing a signed order form | Live | It starts as a draft that someone reviews |
| Building or testing an integration, sending test events | Test | Mistakes there reach nobody |
| Creating meters, products or pricing plans | Test | The live server doesn't offer those tools by default |
| Guided onboarding, or a migration from Stripe Billing | Test | Those guided flows exist only there |
| Learning, a demo, trying something out | Test | Nothing real can change |

Rules for the rest of the conversation:

- **Never switch environment silently.** When a task needs the other one, say so and wait for a yes.
- **Never carry an id across.** Ids belong to one environment. Look the record up again by reference or name.
- **Never treat sandbox figures as real**, or a live record as something to experiment on.
- If the user wants to experiment in live, explain the risk once and offer the sandbox. Drafting is still their call.

## 5. What they can do there

Judge by the tools the chosen server offers, not by memory:

- Only `get_*` tools: read access. For drafting, they reconnect with the OAuth sign-in and write access.
- `create_quote` and `write_quote` too: read and draft.
- `write_pricing_plan` and `create_meter_setup` too: full sandbox access.

Their own role in Solvimon still applies on top. A refused call usually means a missing permission, not a broken
connection.

## 6. Confirm the setup

Show this, leaving out what doesn't apply:

> **Your Solvimon setup**
> Role: Finance
> Platform: Acme (live)
> Access: read and draft
> Billing entity: Acme B.V. (default)

Then offer three things to try, in the user's words, from the row that fits:

| Role | Suggestions |
|---|---|
| Finance | "How is this month's billing run going?" · "Which invoices are overdue?" · "How did MRR develop this year?" |
| Sales | "Draft a quote for Acme" · "Prepare me for the Acme renewal" · "Put this signed order form in Solvimon" |
| Developer | "Add usage metering to our app" · "Why was this event not billed?" · "Set up our pricing in the sandbox" |
| New | "Here is our pricing page, how would this work in Solvimon?" · "Move us off Stripe Billing" · "Show me an invoice in the sandbox" |

If the user came with a task, do that task now instead of showing suggestions.

## 7. Keep it

The setup holds for this conversation. Pass the platform's id as `platform_id` on every call when the sign-in covers
several platforms.

It isn't remembered in a new conversation. Offer once to write it down: in a code project, as a few lines in the
project's `CLAUDE.md`; elsewhere, as text the user can paste into their project instructions. Include role, platform
reference and id, and environment. Never include an API key, a token or customer data. Write to a file only after a yes.

When the user asks to switch, redo only the step that changes and show the new summary.
