---
name: billing-run-review
description: Check the health of a Solvimon monthly billing run or invoicing cycle (what is on track, at risk or still outstanding, revenue at risk, timeliness, variances against last month, delivery and collections) and, before a bulk finalize, whether it is safe to finalize now and what would be skipped. Use when the user asks how this month's billing, invoicing or month-end close is going, what is blocking it, what changed against last month, or whether to finalize the invoices.
---

# Review the billing run

The user's own instructions come first: answer the question they asked, at the depth they asked for. This workflow only
reads. It never finalizes, sends or changes an invoice; finalizing happens in Solvimon Desk.

## 1. Read the run

`get_billing_run {"mode":"status","period":"2026-11"}`. Leave `period` out for the current month; a future month is
refused. A run is the invoices whose invoice date, in the customer's timezone, falls in that month. To look at one
billing entity only, pass `billing_entity_id`.

Lead with the summary, in this order:

1. `overall`: ON_TRACK, ATTENTION ("Needs attention") or ACTION ("At risk"), and why
2. `revenue_at_risk`: not-final invoices, failed finalizes and invoices held up by a reprocess
3. `timeliness`: days from invoice date to final; one day or sooner is on time
4. `next_run`: what comes next and what a finalize would hit

Then name each check with status ACTION or ATTENTION, with its count and amount.

## 2. Read the result carefully

- **UNAVAILABLE is not fine.** The check couldn't be read, often because the user's role lacks a permission. Say so.
- **partial** means a page cap was hit: the count is a lower bound, not the total.
- **Several currencies:** amounts are only in `amounts[]`. Never add up amounts in different currencies.
- **Variance checks** compare final invoice lines with last month and flag a change above the threshold, 25% and 500 by
  default. A customer whose subscription changed is EXPLAINED, not a problem. Use each check's `top` rows for the
  biggest movers; usage lines split a change into quantity and price.
- Every number you give must come from the result. Don't work out figures the result doesn't contain, and say when a
  result came from the cache (`cached`, `as_of`); `"refresh":true` reads again.

## 3. Drill down where the user wants detail

`get_billing_run {"detail":"not_final"}` (with the same `mode` and `period`) returns one check's rows: at most 25, with
`total_count`, a fixed set of `columns` and a `desk_url`. Say when there are more rows than shown. `also_in` names other checks the same
invoice appears in.

When usage looks missing or late, check how far Solvimon has processed it: `get_settings {"section":"processing_status"}`,
and the re-pricing runs with `get_operations {"action":"list","resource_type":"reprocesses"}`.

## 4. Before a bulk finalize

When the user asks whether they can finalize, run the pre-flight:
`get_billing_run {"mode":"preflight","invoice_date":"2026-12-01"}`. Leave `invoice_date` out to use the date the current
drafts carry. Report:

- the verdict: GO, GO_WITH_WARNINGS or HOLD, and its recommendation
- the scope: how many drafts and what amount the finalize would hit
- what is excluded (on-hold drafts the finalize skips) and why
- each blocker and warning

End with the recommendation and point the user to Solvimon Desk for the bulk finalize itself.

## 5. After a finalize

`get_operations {"action":"search","resource_type":"bulk_actions","body":{"filter_fields":[{"name":"type","value":"FINALIZE_INVOICES"}]},"filter":{"limit":"1"}}`
finds the latest finalize run. `get_operations {"action":"list","resource_type":"bulk_action_items","filter":{"bulk_action_id":"bulk_..."}}`
lists the invoices that failed, with their messages.

## Presenting it

A short written summary is usually enough. When the user wants a dashboard or chart, build it only from the result:
status tiles from `overall`, `revenue_at_risk`, `timeliness` and `next_run`; one row per entry in `checks`; `trend` for a
chart of the last six runs; the variance checks' `top` for top movers; and `desk_url` to link rows.
