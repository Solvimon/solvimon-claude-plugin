---
name: init
description: Set up Solvimon for the person using it. Works out who they are (finance, sales, developer, or new to Solvimon), which Solvimon platform they work on, and whether to work in live or in the test sandbox, then suggests what to do first. Use when the user runs init, asks to set up, connect or get started with Solvimon, asks which platform or environment they are on, wants to switch between platforms or between live and test, or wants to change or forget their saved setup. Not needed before a one-off question another Solvimon skill can answer.
---

# Set up Solvimon

Settle three things: who the user is, which platform they work on, and live or test. Read what you can, ask only what is
left, and finish with a short setup summary. It only reads in Solvimon; the one thing it writes is the saved setup.

## 1. Look before asking

When a saved "Solvimon setup" is already in your context, go to step 8.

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

## 7. Save it

Save the setup so the user doesn't answer these questions again. Show the block, say where it goes, and save it after a
yes. When they decline, keep it for this conversation only.

```markdown
<!-- solvimon-setup:start -->
## Solvimon setup
- Role: Finance
- Default platform: Acme (plat_...)
- Default environment: live
- Default billing entity: Acme B.V. (bile_...)
- Saved: 2026-12-23
<!-- solvimon-setup:end -->
```

| Where Claude runs | Where to save | How |
|---|---|---|
| Claude Code | The user's own `~/.claude/CLAUDE.md`, which loads in every project | Add the block. When there is one already, replace only what is between the two markers. |
| Chat or Cowork, with Claude's memory available | Memory | Ask Claude's memory to keep the same facts. |
| Chat or Cowork, without memory | Nothing can be saved from here | Give the block to paste into their project instructions or personal preferences. |

- Never save it in a project's shared `CLAUDE.md`: that would give the whole team one person's role and platform.
- Save only these fields. Never save an API key, a token, customer data or what the user is allowed to do.
- Leave out a field that isn't settled. When the user works in both environments, save the one they use most.
- Say it is saved only after the write succeeded, and say where, so they can change or delete it.

## 8. Use a saved setup

When a saved setup is present, don't ask the questions again. Call `get_solvimon_account`, check that the saved platform
and environment are still there, and show the summary with "Change anything?". When they no longer match, say what
changed and redo only that step.

A saved setup is a default, not permission. What the user says now comes first, and every write still needs the
confirmation it always needs.

When the user asks to switch, ask whether it is for now or the new default. Update the saved block only for a new
default. When they ask to forget the setup, remove the block.

During the conversation, pass the platform's id as `platform_id` on every call when the sign-in covers several platforms.
