# Billing run dashboard

One fixed layout, so this month can be put next to last month. Every number comes from `get_billing_run`. Leave out what
the result doesn't contain; never estimate it.

## Read first

1. `get_billing_run {"mode":"status","period":"2026-11"}`
2. For each check with status ACTION, at most five: the same call with `"detail":"<check key>"`
3. Only when the user is about to finalize: `get_billing_run {"mode":"preflight"}`

## Layout, top to bottom

1. **Header**: "Billing run, November 2026", the platform, live or sandbox, the billing entity if filtered, and `as_of`.
2. **Status line**: `overall.label` in its colour, and one sentence naming the biggest reason.
3. **Four tiles**: revenue at risk, days to final (`timeliness`), invoices not final, and the next run with its countdown.
4. **Needs action**: a table of checks with status ACTION, then ATTENTION. Columns: check, what is wrong, count, amount,
   link. Use each check's `explanation`.
5. **Biggest changes against last month**: up to ten rows from the variance checks' `top`. Columns: customer, product,
   previous, current, change, reason. Put EXPLAINED rows below the flagged ones.
6. **Last six runs**: a line chart of `t_plus_n` from `trend`, oldest first.
7. **On track**: one line naming the checks that passed.
8. **Not checked**: every UNAVAILABLE check and everything in `not_checked`. Never leave this section out when it has
   entries.

## Rules

- Green, amber and red mean ON_TRACK, ATTENTION and ACTION. UNAVAILABLE is grey, never green. Always pair a colour with a word.
- With several currencies, show one row per currency from `amounts[]`. Never show a combined total.
- Mark a `partial` count as "at least".
- Link rows with their `desk_url`. The page holds customer names and amounts, so don't share it for the user.
- No red or amber checks: say the run is on track and keep the page short.
