---
name: migrate-to-solvimon
description: Plan and rehearse a move to Solvimon from Stripe Billing, Metronome or another billing system, from inventory and mapping through draft subscriptions, a comparison of Solvimon's invoice previews with the real invoices, and a cutover plan. Runs in the test sandbox. Use when the user wants to migrate, switch or move billing to Solvimon, compare their current setup with Solvimon, or continue a migration already started.
---

# Migrate to Solvimon

The customer must not notice the move: nobody billed twice, nobody missed, no amount that changed by accident. Rehearse
in the test sandbox and prove the invoices match before planning a cutover.

## Before you start

Work in the test environment. `get_solvimon_account` must show a `base_url` with `test.` in it. If only live is
connected, explain that the guided migration runs on the test server and ask the user to connect `solvimon-test`. You
can still do the inventory and mapping on paper.

Ask, if not known: which system they use now, roughly how many customers and active subscriptions, whether they bill on
usage, and whether there is a deadline.

## 1. Choose the route

| From | Route |
|---|---|
| Stripe Billing | `start_migration {"source":"stripe"}` returns the next phase each time. Follow it and use the rules below as the safety net. |
| Metronome | The [Metronome integration](https://docs.solvimon.com/integrations/data-imports/metronome) in Solvimon Desk imports customers, billable metrics and products, in that order, and can keep usage in sync. Prices and contracts are done by hand. |
| Another system or spreadsheets | The same phases by hand, from exports the user provides. Say there is no guided flow. |

`start_migration` only gives guidance. It changes nothing and never calls Stripe. Read Stripe through Stripe's own
connector, with read-only access. Never ask the user to paste a Stripe or Solvimon key in the chat.

## 2. The phases

Finish one, show the result, and get a yes before the next.

1. **Inventory.** Count products, prices, customers, active subscriptions, discounts, trials, usage-based prices, tax
   setup and open invoices. The user confirms the counts. A count that can't be confirmed stops the migration here.
2. **Mapping.** One row per price: what it is now, what it becomes, and any difference. List what has no direct match,
   such as trials, and let the user decide. Don't settle it quietly. For the structure itself, use design-pricing.
3. **Catalog.** Products, meters and plans as drafts in the sandbox. Check tier edges with one worked example each side
   of the boundary: Stripe's `up_to` includes the number itself.
4. **Customers.** Use the old system's customer id as `reference`, so records can be matched later and usage finds them. Report missing legal
   names, addresses and tax ids instead of filling them in.
5. **Draft subscriptions.** Keep each customer's start date, billing day, currency, term and negotiated price. Start
   with 3 to 5 that cover the hard cases: a discount, a tier, usage, a second currency.
6. **Shadow cycle.** Compare Solvimon's invoice previews with the real invoices for the same period. See step 3.
7. **Cutover plan.** Written, dated, and agreed. See step 4.

## 3. Compare invoices

For each customer in the sample: old total, Solvimon total, difference, reason. Compare before tax first, then tax.

- A difference is **explained** only when you can name the line and the cause.
- Never dismiss one as rounding without showing the rounding.
- Usage has to be the same usage. Load the same events and period, or say the comparison covers fixed fees only.
- Report how many matched, how many are explained and how many are open. Any open difference means not ready.

## 4. Plan the cutover, don't perform it

This skill ends with a plan the user's team and Solvimon carry out. Never cancel a subscription in the old system or
activate one in live. The plan covers:

- The date, on a billing period boundary where possible
- For each customer, the last period the old system bills and the first Solvimon bills, with no gap and no overlap
- Who stops the old subscriptions, who activates the new ones, and in what order
- Payment methods and mandates: how they move, and what happens to customers whose method can't. Confirm this with
  Solvimon and the payment provider
- Unpaid invoices and unused credits: where they stay
- What customers are told, and when
- How to go back, and until when that is possible

Test ids don't exist in live, so the catalog and customers are created again there. By default the live server doesn't
offer the tools to build pricing; agree with Solvimon who does it.

## 5. Report progress

Whenever you stop, give the phase, what is confirmed, what is open and the next step. In a new conversation, call
`start_migration` again for Stripe and ask the user what was confirmed. Don't assume a phase is done.

Documentation: [start_migration](https://docs.solvimon.com/mcp-server/tools/start-migration) ·
[Plan your go-live](https://docs.solvimon.com/platform-guides/getting-started/onboarding-and-tutorials/plan-your-go-live)
