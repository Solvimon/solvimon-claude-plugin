---
name: revenue-and-exports
description: Answer company-wide revenue questions from Solvimon's analytics (revenue by product, plan, currency or month, invoiced MRR and ARR, churn, expansion, usage-based revenue, deferred and recognised revenue) and produce finance exports (invoice lines, tax, revenue recognition, e-invoicing, metering) as a file. Use when the user asks how revenue, MRR or ARR developed, which products or customers drive revenue, or wants a finance report or export for a period. For the health of the current billing run, use billing-run-review.
---

# Revenue and exports

The user's own instructions come first: answer the question they asked, for the period they asked about.

Two tools, for two kinds of question:

- **A number or a trend** ("how did revenue develop this year?"): `analytics`, which returns aggregated rows.
- **A file** ("give me September's invoice lines"): `get_reports`, which returns a link to the file, not rows.

## Before you start

Use the platform and environment settled in this conversation. When they aren't settled, work in live: call
`get_solvimon_account` once on the live server (`solvimon`). Use the sandbox server (`solvimon-test`) only when the user
says test or sandbox, and say so when an answer comes from it. Both servers have tools with the same names, so keep
every call on the server you chose. When that server isn't connected, say so and ask; never fall back to the other one.

If the account call lists several platforms, ask which one and pass its id as `platform_id` on every call. Ids never
carry over between live and test: look the record up again by name or reference. Don't run the full `setup` skill for a
single question.

For how a Solvimon feature works in general, use `search_docs` and link the page. It says nothing about this account.

## 1. Numbers with analytics

Always in this order, and never guess a field name:

1. `analytics {"action":"list_datasets"}` to get the `datasetId`.
2. `analytics {"action":"list_fields"}` for the dimensions and measures. It may return the fields of every model, not
   only the dataset you named: use the fields whose `model` matches the dataset's `model` from step 1. Field names are
   `model.field`; a query naming any other field is refused.
3. `analytics {"action":"query","query":{...}}`, for example:
   `{"datasetId":"<id>","measures":["<revenue measure>"],"dimensions":["<product dimension>"],"timeDimensions":[{"dimension":"<time dimension>","dateRange":"last 12 months","granularity":"month"}]}`.

When a query returns `"error":"Continue wait"` with no data, the result is still being computed: send the same query
again (a few times if needed). Never report it as zero revenue.

On the revenue dataset, useful measures are the final revenue amount, recurring, usage and one-off revenue,
`mrr_last_month` (recurring FINAL revenue of the last full month, no date range needed) and `arr_run_rate`
(that MRR × 12). Choose the time dimension on purpose: the billing-period month is when the service was delivered, the
invoice month is when it was billed; say which one you used.

`dateRange` takes `this year`, `last 12 months`, `2026-Q3`, `2026-10` or a `[from, to]` pair. Report the dates the
answer's `resolved_date_ranges` says were used. Scope to one or more customers with `"customer_id":"cust_..."` on the
call.

**MRR and ARR in analytics are built from invoiced revenue.** Say so every time you quote them. Contracted or committed
recurring revenue is not an analytics measure: for that, read the subscriptions and their pricing with `get_subscriptions`,
or produce a report (step 2), and say which one the figure is.

Keep currencies apart. Revenue measures are usually in the platform's reporting currency (look for
`reporting_currency` in the result): say the figures are converted into it. Otherwise group by currency and never add
currencies together.

## 2. Files with get_reports

For a one-off export:
`get_reports {"action":"generate","report_code":"INVOICE_LINE","from_date":"2026-09-01","to_date":"2026-10-01"}`.
`to_date` is the first day after the period: all of September ends on 2026-10-01. Dates filter on the invoice's
billing period, not on when it was finalised.

Common report codes: `INVOICE_LINE`, `INVOICE_HEADER`, `INVOICE_TAX`, `REVENUE_RECOGNITION`, `E_INVOICING`, `METERING`,
`CUSTOMER`, `PRICING_PLAN_SUBSCRIPTION`, `PAYMENT`. `get_reports {"action":"list","resource_type":"report_definitions"}`
lists every one with the parameters it takes.

For a quick invoice overview by invoice date instead:
`get_reports {"action":"generate","overview":"invoice_lines","parameters":{"invoice_date":"2026-01-01..2026-11"}}`
(also `invoice_tax` and `invoice_headers`, with filters such as `customer_id` or `paid` in `parameters`).

- The result is `status=ready` with a link that expires shortly, or `status=pending` with a
  `report_generate_request_id`: then fetch it with
  `get_reports {"action":"download_url","resource_type":"generate_requests","id":"<request id>"}`. A report can stay
  pending for minutes. If it is still pending, give the user the request id and say you can fetch the link when they
  ask; don't loop on it.
- Reports have no page in Solvimon Desk, so there is no lasting link. When a link has expired, call `download_url` again.
- Each generate queues a new report job. Don't generate the same report twice to check on it.
- "Did last night's export run?" is a read, not a new report:
  `get_reports {"action":"list","resource_type":"report_subscriptions"}` for the scheduled exports, then search
  `reports` or `generate_requests`.

## 3. Answer

Lead with the figure or the trend in a sentence, then a short table. State the period and the measure behind every
number, and that MRR/ARR is invoiced. Every figure must come from the result: say when a number is your own sum or
ratio. When the user wants a chart, build it only from the rows returned. For a file, give the link, what it contains
and the period, and that the link expires.
