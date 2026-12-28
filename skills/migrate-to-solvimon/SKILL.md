---
name: migrate-to-solvimon
description: Plan and rehearse a move to Solvimon from Stripe Billing, Metronome or another billing system in the test sandbox, and compare Solvimon's invoice previews with the real invoices before any cutover. Use when the user wants to migrate, switch or move billing to Solvimon, compare their current setup with Solvimon, or continue a migration already started.
---

# Migrate to Solvimon

The customer must not notice the move: nobody billed twice, nobody missed, no amount that changed by accident. Rehearse
in the test sandbox and prove the invoices match before planning a cutover.

## Before you start

Work in the test environment. Keep every call on the `solvimon-test` server; `solvimon` is live and has tools with the
same names. `get_solvimon_account` on `solvimon-test` must show a `base_url` with `test.` in it. If only live is
connected, explain that the guided migration runs on the test server and ask the user to connect it.

## 1. Choose the route

- **Stripe Billing**: `start_migration {"source":"stripe"}`. Go to step 2.
- **Metronome**: the [Metronome integration](https://docs.solvimon.com/integrations/data-imports/metronome) in Solvimon
  Desk imports customers, billable metrics and products. Prices and contracts are done by hand.
- **Another system or spreadsheets**: there is no guided flow; say so. Work from exports the user provides, in the order
  of the [start_migration page](https://docs.solvimon.com/mcp-server/tools/start-migration), and apply step 3.

## 2. Follow the tool

`start_migration` decides the phases, their order and when each one is done. Don't add, skip or reorder phases.

1. Do what `next_phase` says, using its `mapping` and `done_when`.
2. Show the user the result and get a yes.
3. Call `start_migration` again with the confirmed phases and any counts it asks for, in the fields its input schema
   names. It remembers nothing between calls, so send everything confirmed so far every time.

The tool only gives guidance: it changes nothing and never calls Stripe. Read Stripe through Stripe's own connector,
with read-only access.

When you stop, list the confirmed phases and counts, what is open and the next step, so the user can continue in a new
conversation. There, ask for that list before calling the tool. Don't assume a phase is done.

## 3. Safety rules

- **Never ask for a Stripe or Solvimon key in the chat.**
- **Never settle a gap quietly.** List what has no direct match, such as trials, and let the user decide. Report missing
  legal names, addresses and tax ids instead of filling them in.
- **Never call a difference rounding without showing the rounding.** A difference between a preview and the real invoice
  is explained only when you can name the line and the cause. Any open difference means not ready.
- **Compare the same usage and period**, or say the comparison covers fixed fees only.
- **Never cancel a subscription in the old system, move a payment method or activate anything in live.** The cutover is
  a written plan that the user's team carries out: who is billed where from which date, with no gap and no overlap, and
  how to go back.
- **Never carry a test id to live.** The catalog and customers are created again there.
