# API reference

Source: the `solvimon` agent skill on docs.solvimon.com. Read the linked API page before relying on a field that isn't shown here.

All endpoints are relative to the base URL (`https://test.api.solvimon.com/v1` in sandbox). Authenticate every request with the `X-API-KEY` header.

### Conventions

- **ID or reference in paths**: endpoints written as `{idOrReference}` accept either the Solvimon resource ID (e.g. `cust_zwDeN40tsF98JTBsea1j`) or the custom `reference` you set on the resource.
- **Lifecycle actions**: catalog resources (customers, products, product items, meters, plans) share `POST .../{idOrReference}/activate`, `/deprecate`, and `/archive` action endpoints.
- **Search**: most list resources also expose `POST .../search` with a filter body, in addition to `GET` list endpoints.
- **Pagination**: list responses return an envelope:

```json
{
  "data": [ ... ],
  "limit": 10,
  "page": 1,
  "total_number_of_pages": 4,
  "links": { "first": "...", "previous": null, "current": "...", "next": "..." }
}
```

### Configuration API

#### Customers

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/v1/customers` | Create a customer |
| GET | `/v1/customers` | List customers |
| PUT | `/v1/customers` | Upsert a customer by reference |
| POST | `/v1/customers/search` | Search customers |
| GET / PATCH / DELETE | `/v1/customers/{idOrReference}` | Get, update, or delete a customer |
| POST | `/v1/customers/{idOrReference}/activate` | Activate a draft customer |
| POST | `/v1/customers/{idOrReference}/deprecate` | Deprecate a customer |
| POST | `/v1/customers/{idOrReference}/archive` | Archive a customer |
| GET | `/v1/customers/{idOrReference}/entitlements` | Get a customer's entitlements |
| POST | `/v1/customers/{idOrReference}/wallets/balance` | Get wallet balances |
| POST | `/v1/customers/validate-tax-id` | Validate a tax ID |

#### Products, product items, product categories

Products, product items, and product categories all follow the same pattern (shown for products):

| Method | Path | Purpose |
|--------|------|---------|
| POST / GET / PUT | `/v1/products` | Create, list, upsert |
| POST | `/v1/products/search` | Search |
| GET / PATCH / DELETE | `/v1/products/{idOrReference}` | Get, update, delete |
| POST | `/v1/products/{idOrReference}/activate` etc. | Lifecycle actions |

Replace `products` with `product-items` or `product-categories` for the other two. Usage-based product items set `model_type: "USAGE_BASED"` and link a `meter_value_calculation_id`.

#### Pricing plans

| Method | Path | Purpose |
|--------|------|---------|
| POST / GET / PUT | `/v1/pricing-plans` | Create, list, upsert plans |
| POST | `/v1/pricing-plans/search` | Search plans |
| GET / PATCH / DELETE | `/v1/pricing-plans/{idOrReference}` | Get, update, delete a plan |
| POST / GET / PUT / PATCH / DELETE | `/v1/pricing-plan-versions[/{id}]` | Manage plan versions |
| POST | `/v1/pricings` | Create pricing entries for a version's items |
| POST / GET / ... | `/v1/pricing-plan-schedules` | Manage subscription schedules |
| POST | `/v1/pricing-plan-schedules/{id}/copy` | Copy a schedule |
| POST | `/v1/pricing-plan-schedules/{id}/migrate` | Migrate a schedule to another plan version |

#### Subscriptions

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/v1/pricing-plan-subscriptions/init` | Create subscription + first schedule in one call (recommended) |
| POST / GET / PUT | `/v1/pricing-plan-subscriptions` | Create, list, upsert |
| POST | `/v1/pricing-plan-subscriptions/search` | Search subscriptions |
| GET / PATCH / DELETE | `/v1/pricing-plan-subscriptions/{id}` | Get, update, delete |
| POST | `/v1/pricing-plan-subscriptions/{id}/cancel` | Cancel (types: NOW, NEXT_BILLING_PERIOD, AFTER_INITIAL_TERM, DATE, UNDO) |
| POST | `/v1/pricing-plan-subscriptions/{id}/void` | Void a wrongly created subscription |
| POST | `/v1/pricing-plan-subscriptions/{id}/copy` | Copy a subscription |
| POST | `/v1/pricing-plan-subscriptions/{id}/update-payment-method` | Update payment method |
| POST | `/v1/pricing-plan-subscriptions/{id}/archive` | Archive |

#### Meters

| Method | Path | Purpose |
|--------|------|---------|
| POST / GET | `/v1/meters` | Create, list meters |
| GET / PATCH / DELETE | `/v1/meters/{idOrReference}` | Get, update, delete |
| POST / GET / ... | `/v1/meter-properties` | Manage meter properties (event dimensions) |
| POST / GET / ... | `/v1/meter-values` | Manage meter values (the measured quantity) |
| POST / GET / ... | `/v1/meter-value-calculations` | Manage calculations (SUM, MAX, MIN, UNIQUE, AVERAGE, rolling variants) |
| GET | `/v1/meters/{idOrReference}/meter-data-file` | Get the ingestion header file for CSV uploads |

#### Features and entitlements

| Method | Path | Purpose |
|--------|------|---------|
| POST / GET / PUT | `/v1/features` | Create, list, upsert features |
| GET / PATCH / DELETE | `/v1/features/{id}` | Get, update, delete |
| GET | `/v1/customers/{idOrReference}/entitlements` | Customer entitlements |
| GET | `/v1/platforms/{id}/entitlements` | Platform entitlements |

The Configuration API also covers coupons, wallets and wallet types, credit types, billing entities, and webhook endpoint management, following the same CRUD + search + lifecycle patterns.

### Transaction API

#### Invoices and credit notes

There is no separate credit-note resource: a credit note is an invoice with `type: "CREDIT"` (or `"ONE_OFF_CREDIT"`), created by crediting an existing invoice.

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/v1/invoices` | Create a one-off invoice or one-off credit note |
| GET | `/v1/invoices` | List invoices |
| POST | `/v1/invoices/search` | Search invoices |
| POST | `/v1/invoices/preview` | Preview an invoice before creating it |
| GET / PATCH | `/v1/invoices/{id}` | Get or update an invoice |
| POST | `/v1/invoices/{id}/credit` | Create a credit note for an invoice (empty body = full credit; `periods` for partial; `credit_details_source`: CURRENT or ORIGINAL) |
| POST | `/v1/invoices/{id}/credit_and_copy` | Credit the invoice and create an editable copy for reissue |
| POST | `/v1/invoices/{id}/refund` | Refund a credit note |
| POST | `/v1/invoices/{id}/add-line` | Add a line to an invoice |
| POST / PUT / DELETE | `/v1/invoices/{id}/lines[/{lineId}]` | Manage invoice lines |
| POST | `/v1/invoices/{id}/pay` | Trigger payment |
| POST | `/v1/invoices/{id}/send_by_email` | Email the invoice |
| POST | `/v1/invoices/{id}/export_to_erp` | Export to a connected ERP |
| POST | `/v1/invoices/{id}/refresh` | Refresh an open invoice |
| GET | `/v1/invoices/{id}/pdf` | Download PDF |
| GET | `/v1/invoices/{id}/ubl21` | Download UBL 2.1 e-invoice |
| GET | `/v1/invoices/{id}/payments` | List payments on the invoice |
| POST | `/v1/invoices/charge-on-demand-pricing-items` | Charge on-demand pricing items |

The Transaction API also covers payments, payment requests and schedules, wallet grants, report generation, customer portal URLs, and bulk actions.

### Event API

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/v1/events/ingest` | Ingest a single usage event |
| POST | `/v1/events/ingest-list` | Ingest a batch of usage events |
| POST | `/v1/events/calculate` | Calculate the cost of an event without ingesting |
| GET | `/v1/events` | List ingested events |
| GET | `/v1/events/{id}` | Get an event |
| GET | `/v1/events/{id}/event_trace` | Trace how an event was processed |
| POST | `/v1/events/delete` | Mark events deleted |
| POST | `/v1/reprocess` | Reprocess stored raw events after fixing meter config |

`POST /v1/ingest/meter-data` and `/v1/ingest/meter-datas` are the legacy paths for the same two endpoints. Build against `/v1/events`. See [events.md](events.md) for the request schema.

### Identity API

Manages users, teams, roles, API keys, OAuth clients, authentication providers, and audit records. Most integrations only need it for API key management (`/v1/api-keys`) and audit trails (`/v1/audit-records`).
