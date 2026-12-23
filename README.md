# Solvimon for Claude

This plugin connects Claude to your Solvimon account. Solvimon is a billing and metering platform.

The plugin has skills for finance, sales and developers. It operates in Claude (chat), Cowork and Claude Code.

## Start

1. Install the plugin.
2. Sign in to Solvimon when Claude tells you to.
3. Run `init`, or type "Set up Solvimon".

`init` finds your role, your platform and the correct environment (live or test). This step is optional. The other skills
also find the platform and the environment.

`init` can save these settings. Then you do not have to set them again. In Claude Code, it saves them in your personal
`~/.claude/CLAUDE.md` file. In Claude chat and Cowork, it uses the memory of Claude, or gives you text to paste into your
project instructions. Claude asks you before it saves the settings.

## Skills

| User | Skill | Function |
|---|---|---|
| All | `init` | Sets your role, platform and environment |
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
| `solvimon` | `https://mcp.solvimon.com` | Read live data. Draft quotes and customers. |
| `solvimon-test` | `https://test.mcp.solvimon.com` | Build pricing. Test an integration or a migration. |

Claude asks you before it changes from one environment to the other.

## Safety

**Drafts.** Claude makes new customers, subscriptions and quotes in live as drafts. A draft does not bill a customer.
Solvimon does not send a draft to a customer.

**Confirmation.** Claude asks for your confirmation before it finalizes a quote or deletes a draft quote.

**Solvimon Desk.** Usually, you send, sign, accept and activate in Solvimon Desk. Some connections also let Claude record an
acceptance or request a signature. Claude does this only if you ask for it and then confirm it.

> **CAUTION:** A signature request goes to the customer immediately. If you use DocuSign, a completed signature also starts
> a subscription that bills the customer.

## Data and access

- `init` saves only your role, platform, environment and billing entity. To remove them, tell Claude to forget the setup.
- The plugin uses OAuth. It does not keep your credentials, and it does not ask for an API key.
- Claude sends its requests to the two Solvimon servers in the table above.
- Your Solvimon role controls the data that Claude can read and change.
- The plugin does not collect usage data. It contains no scripts and no hooks.
- To attach a signed order form, upload the PDF in Solvimon Desk. Then give Claude the document ID.

## Requirements

- You must have a Solvimon account.
- Solvimon must enable live access for your account. To get access, [contact Solvimon](https://www.solvimon.com/contact).
- To draft, you must sign in with write access. With read access, Claude can only answer questions.
- `design-pricing` and `build-with-solvimon` can give advice without an account.

## Maintenance

The file `evals/trigger-prompts.json` contains test prompts. Each prompt shows the skill that must start. Do a test with
these prompts after you change a skill description.

## Links

- [Documentation](https://docs.solvimon.com)
- [Support](https://docs.solvimon.com/platform-guides/getting-started)
- [Privacy policy](https://www.solvimon.com/legal/privacy)
- [Terms](https://www.solvimon.com/legal/terms-conditions)

## License

MIT. Refer to `LICENSE`.
