# Solvimon for Claude

Solvimon is a billing and metering platform covering quote-to-cash: CPQ, subscriptions, usage metering, invoicing,
payments and e-invoicing. This plugin connects Claude to your Solvimon account and adds skills for the work finance
and sales teams do in it most: drafting quotes, turning a signed order form into a quote, checking the monthly billing
run, answering what a customer owes, and reviewing pricing plans.

The plugin works in Claude (chat), Cowork and Claude Code.

## What it does

| Skill | Use it to |
|---|---|
| `draft-quote` | Draft a quote for a customer on one of your pricing plans: start date, term, payment term, discounts, negotiated prices, ramps and upgrades. It checks the quote before anything is written and finalizes it only when you confirm. |
| `import-order-form` | Turn a signed order form or contract into a draft quote that matches it, reconciled line by line against Solvimon's own numbers, with the signed PDF attached. |
| `billing-run-review` | See how this month's billing run is going, what is still outstanding, and whether it is safe to bulk-finalize. |
| `customer-billing` | Look up a customer's invoices (open, overdue, paid, upcoming) and subscriptions. |
| `review-pricing-plan` | Review a pricing plan's versions, prices, billing periods and currencies, and flag what looks wrong. |
| `usage-and-credits` | Check a customer's usage against their limits, their credits remaining, why credits dropped, and whether auto top-up will fire. |
| `explain-invoice` | Explain an invoice line by line, trace usage to the invoice it landed on, see who changed what, and check whether an invoice email or reminder went out. |
| `revenue-and-exports` | Answer revenue and invoiced-MRR questions from Solvimon analytics, and produce finance exports (invoice lines, tax, revenue recognition) as a file. |

Ask in your own words, for example "Draft a quote for Acme on our Growth plan starting 1 January", "Here is the signed
order form for Lighthouse, put it in Solvimon", "How is November's billing run going?", "How many credits does Acme
have left?", "Why is Acme's October invoice so much higher?" or "Give me September's invoice lines as a CSV".

## What it connects to

The plugin contains no code, hooks or scripts. It adds one MCP server and the skills above:

- **Server:** `https://mcp.solvimon.com`, Solvimon's hosted MCP server, the same server as the Solvimon connector in
  Claude's connector directory.
- **Sign-in:** OAuth. The first time Claude uses Solvimon you sign in to Solvimon and choose which platform to connect.
  The plugin stores no credentials and asks for no API key.
- **What is sent:** the requests Claude makes to that server on your behalf (for example a customer search or a draft
  quote), and, when you import an order form, the signed PDF you choose. Nothing is sent anywhere else.
- **Permissions:** the server acts as your Solvimon user, so it only shows and changes what your own role allows.

## What it never does

The server only drafts. It never activates, sends, signs, charges or refunds anything. Customers and subscriptions are
created as drafts, quotes stop at draft (or finalized, once you confirm), and every result links to the record in
Solvimon Desk, where someone on your team reviews and activates it. Finalizing a quote and deleting a draft quote both
ask for your confirmation first.

## Requirements

- A Solvimon account. Drafting needs the OAuth sign-in with write access; with read access only, the skills answer
  questions but can't draft.
- Each skill names the Solvimon tools it uses. They are the same tools the Solvimon connector offers.

## Links

- Documentation: https://docs.solvimon.com
- Support: https://docs.solvimon.com/platform-guides/getting-started
- Privacy policy: https://www.solvimon.com/legal/privacy
- Terms: https://www.solvimon.com/legal/terms-conditions

## License

MIT. See `LICENSE`.
