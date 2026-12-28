# Solvimon for Claude

This plugin connects Claude to your Solvimon account. Solvimon is a billing and metering platform.

The plugin has skills for finance, sales and developers. It operates in Claude (chat), Cowork and Claude Code.

## Start

1. Install the plugin.
2. Sign in to Solvimon when Claude tells you to.
3. In Claude Code, run `/solvimon:setup`. In Claude chat or Cowork, type "Set up Solvimon".

The `setup` skill finds your role, your platform and the correct environment (live or test). This step is optional. The
setup applies only to the current conversation. The plugin does not save it.

## Skills

| User | Skill | Function |
|---|---|---|
| All | `setup` | Finds your role, platform and environment |
| Finance | `billing-run-review` | Shows the status of the monthly billing run |
| Finance | `customer-billing` | Shows the invoices, payments and subscriptions of a customer |
| Finance | `explain-invoice` | Explains each line of an invoice |
| Finance | `revenue-and-exports` | Shows revenue, MRR and ARR, and makes finance reports |
| Finance, sales | `usage-and-credits` | Compares usage with limits, and shows the remaining credits |
| Sales | `draft-quote` | Makes, checks and finalizes a quote |
| Sales | `import-order-form` | Makes a draft quote from a signed order form |
| Sales | `review-customer` | Makes a customer summary before a renewal or a call |
| Pricing | `design-pricing` | Changes a pricing page into a design for meters, products and plans |
| Pricing | `review-pricing-plan` | Finds errors in a pricing plan |
| Developers | `build-with-solvimon` | Helps you add metering, subscriptions and webhooks to your application |
| Developers | `troubleshoot-solvimon` | Finds the cause of a failed webhook, event, sync or payment |
| Developers | `migrate-to-solvimon` | Tests a move from Stripe Billing, Metronome or a different system |

## Examples

- "How is the billing run for this month?"
- "Why is the October invoice for Acme higher?"
- "Draft a quote for Acme on the Growth plan from 1 January."
- "Here is our pricing page. How do we set this up in Solvimon?"
- "Our webhooks stopped. Find the cause."

## Live and test

The plugin has two connections. Sign in only to the connections that you use.

| Connection | Address | Use |
|---|---|---|
| `solvimon` | `https://mcp.solvimon.com` | Read live data. Draft quotes, customers and subscriptions. |
| `solvimon-test` | `https://test.mcp.solvimon.com` | Build pricing. Test an integration or a migration. |

The `solvimon` connection uses the same server as the Solvimon connector in the Claude connector directory.

Most skills use live, unless you tell Claude to use test. The skills that build pricing, an integration or a migration
use test. Claude asks you before it changes from one environment to the other.

## Safety

**Drafts.** In live, Claude makes new customers, subscriptions and quotes as drafts. A draft does not bill a customer.

**Confirmation.** Claude asks for your confirmation before it finalizes a quote or deletes a draft quote.

**Solvimon Desk.** Use Solvimon Desk to send, sign and accept a quote, and to activate a customer or a
subscription. The skills do not do these steps in live.

**Invoices.** No skill changes an invoice. But the live connection has a tool that can add or remove a line on a draft
invoice or an open invoice. Claude must show you the change and get your confirmation first.

> **CAUTION:** An open invoice is not a draft. If you add a line to an open invoice, Solvimon bills that line to the
> customer when the invoice becomes final.

## Data and access

**What is sent.** Claude sends its requests to the two Solvimon servers in the table above. A request contains the data
that the task needs, for example a customer name or the terms of a quote. When you import an order form, Claude sends
the contract data that it reads from the PDF. The plugin does not send data to other servers.

- To attach a signed order form, upload the PDF in Solvimon Desk. Then give Claude the document ID.
- The plugin uses OAuth. It does not keep your credentials, and it does not ask for an API key.
- Your Solvimon role controls the data that Claude can read and change.
- The plugin does not collect usage data. It runs no scripts and no hooks.

## Requirements

- You must have a Solvimon account.
- Solvimon must enable live access for your account. To get access, [contact Solvimon](https://www.solvimon.com/contact).
- To draft, you must sign in with write access. With read access, Claude can only answer questions.
- `design-pricing` and `build-with-solvimon` can give advice without an account.

## API guide for developers

Solvimon publishes an API guide as a skill for coding agents. The `build-with-solvimon` skill reads this guide from the
documentation site. To install the guide on your computer, use this command:

```bash
npx skills add https://docs.solvimon.com
```

## Support

- Write a message in the Solvimon support channel of your company in Slack.
- As an alternative, click **Need help?** in Solvimon Desk. This opens the help center.

## Maintenance

The file `evals/trigger-prompts.json` contains test prompts. Each prompt shows the skill that must start. The
`environment_routing` prompts show the connection that Claude must use. Do a test with these prompts after you change a
skill.

Also make sure that each tool name in the skills is in the
[Solvimon tool reference](https://docs.solvimon.com/mcp-server/tools/llms.txt).

Do not add scripts to this repository. The Claude plugin directory refuses them.

## Links

- [Documentation](https://docs.solvimon.com)
- [Privacy policy](https://www.solvimon.com/legal/privacy)
- [Terms](https://www.solvimon.com/legal/terms-conditions)

## License

MIT. Refer to `LICENSE`.
