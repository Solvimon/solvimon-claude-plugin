# Statuses, types and id prefixes

Source: the `solvimon` agent skill on docs.solvimon.com. Read the linked API page before relying on a field that isn't shown here.

### Shared resource lifecycle

Meters, products, product items, pricing plans, and plan versions share one lifecycle:

| Status | Meaning |
|--------|---------|
| `DRAFT` | Editable and deletable; cannot be assigned or used for billing |
| `ACTIVE` | Live and immutable; create a new version to change it |
| `DEPRECATED` | Cannot be assigned to new customers; keeps working for existing ones |
| `ARCHIVED` | Soft-deleted and hidden; recoverable |

Customers follow the same lifecycle plus a `CLOSED` status. Transitions are driven by the `/activate`, `/deprecate`, and `/archive` action endpoints.

### Subscription statuses

| Status | Meaning |
|--------|---------|
| `DRAFT` | Created but not activated; does not bill |
| `ACTIVE` | Running contract; most terms locked, invoicing live |
| `CANCELLED` | Legitimately ended; issued invoices remain valid |
| `VOID` | Retracted as wrongly created; Draft and Open invoices voided with it |
| `ARCHIVED` | Terminal, hidden |

Notes:
- All subscriptions start in `DRAFT` and must be explicitly activated.
- Cancelling mid-period still bills recurring costs for the full billing period by default.
- Cancel request `type` values: `NOW` (optionally `cancel_dunning_actions: true`), `NEXT_BILLING_PERIOD`, `AFTER_INITIAL_TERM`, `DATE` (with `cancel_at`), `UNDO` (revert a scheduled cancellation that has not taken effect).
- Voiding never touches Final invoices; correct those with a credit note.
- Subscription `type` values: `BILLING` (normal), `QUOTE`, `TEMPLATE`.

### Invoice lifecycle

| Status | Meaning |
|--------|---------|
| Future | Billing period has not started yet; no charges accrued |
| Open | Billing period in progress; invoice updates as usage arrives |
| Draft | Period concluded (transition about 2 hours after period end); adjustable during the grace period (8 hours by default) |
| Final | Invoice number assigned; irreversible and unchangeable; corrections only via credit note |
| Empty | Period produced no chargeable items; like Final but without an invoice number |
| Void | Invalidated; only Open or Draft invoices can be voided; retained for audit |
| Archived | Terminal, hidden |

Notes:
- **On-Hold** and **Paid** appear as statuses in Desk but are the API booleans `on_hold` and `paid`, not `status` values. Holding keeps an invoice in Draft; releasing the hold schedules finalization in 8 hours.
- Invoice `type` values: `STANDARD`, `CREDIT`, `ONE_OFF`, `ONE_OFF_CREDIT`. Credit notes carry a `CR` prefix in their invoice number and follow the normal invoice lifecycle starting in Draft.

### Pricing and other type enums

| Enum | Values |
|------|--------|
| Pricing item config `type` | `FLAT`, `TIERED` (progressive), `TOP_TIERED` (volume), `STAIR_STEP`, `FIXED`, `FLAT_TOP_UP`, `TIERED_TOP_UP`, `STAIR_STEP_TOP_UP`, `PASS_THROUGH`, `NONE`. Percentage-based charging is not a `type`; it is configured via a `percentage` on the pricing item config. |
| Meter calculation `calculation_type` | `SUM`, `MAX`, `MIN`, `UNIQUE`, `AVERAGE`. Rolling calculations (state carried forward across periods, e.g. for delta-style events such as seat changes) are not a separate type; set `persist: true` on the calculation. |
| Pricing plan `type` | `STANDARD`, `CUSTOM` |
| Feature `type` | `SWITCH`, `NUMBER`, `ENUM`, `AMOUNT`, `STRING` |
| Customer `type` | `ORGANIZATION`, `INDIVIDUAL` |

### Resource ID prefixes

IDs follow the pattern `prefix_` plus roughly 20 base62 characters, e.g. `cust_zwDeN40tsF98JTBsea1j`.

| Prefix | Resource |
|--------|----------|
| `cust_` | Customer |
| `prod_` | Product |
| `proi_` | Product item |
| `pric_` | Pricing |
| `prii_` | Pricing item |
| `pico_` | Pricing item config |
| `ppve_` | Pricing plan version |
| `ppsc_` | Pricing plan schedule |
| `ppsu_` | Pricing plan subscription |
| `metr_` | Meter |
| `metp_` | Meter property |
| `metv_` | Meter value |
| `mvca_` | Meter value calculation |
| `feat_` | Feature |
| `invo_` | Invoice |
| `bile_` | Billing entity |
| `cont_` | Contact |
| `quot_` | Quote |
| `user_` | User (Identity API) |

Most Configuration endpoints accept either the Solvimon ID or your own `reference` in the path, so you rarely need to store Solvimon IDs if you set references consistently.
