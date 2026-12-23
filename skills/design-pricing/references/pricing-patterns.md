# From pricing words to Solvimon

## Which item type

| The pricing page says | Item type | Note |
|---|---|---|
| "€99 per month", "annual platform fee" | RECURRING | Flat fee |
| "€15 per user", "per seat" | PER_SEAT | Seat count is set per subscription |
| "per API call", "per GB", "per 1M tokens", "per transaction" | USAGE_BASED | Needs a meter value calculation |
| "Setup fee", "onboarding" | ONE_OFF | |
| "1,000 credits per month", "buy credits" | CREDITS | Needs a credit type and a wallet |
| "SSO", "up to 5 projects", "priority support" | A feature, not an item | An entitlement on the plan; your app enforces it |

## Which pricing method

| Wording | Method | Watch for |
|---|---|---|
| One price for every unit | FLAT | Set the block size for "per 1,000" |
| "First 100 at €1, next 900 at €0.80" | TIERED (progressive) | Each unit keeps its own tier's price |
| "Over 100 units, all units cost €0.80" | TOP_TIERED (volume) | Crossing a tier can lower the bill |
| "Up to 1,000: €50. Up to 5,000: €200" | STAIR_STEP | One fixed price per step |
| "2.9% of the amount" | A percentage on the item | The meter value is money; a minimum and maximum are possible |
| "Price depends on model, region or card type" | Pricing rules on a meter property | The event must carry that property |

"Volume pricing" and "tiered pricing" are used loosely. Confirm with one worked number, for example what 1,500 units cost.

## Which meter calculation

| Billing on | Calculation |
|---|---|
| Total used in the period | SUM |
| Highest level reached | MAX |
| Lowest level | MIN |
| Average level | AVERAGE |
| Distinct users or devices | UNIQUE |
| A level that carries into the next period | Any of these with `persist: true` |

Send one event per billable action and let the meter add them up. Totals calculated in the app make later price changes
harder.

## Credits or plain usage?

| | Plain usage | Prepaid credits |
|---|---|---|
| Customer pays | After using | Before using |
| Suits | Predictable use, larger contracts | AI features, self-serve, many different actions |
| Extra to decide | Spend alerts | Credit rates, expiry, top-ups, what happens at zero |

## Documentation

- [Pricing models for AI products](https://docs.solvimon.com/platform-guides/pricing-use-cases/pricing-models-for-ai-products)
- [How to bill for LLM tokens](https://docs.solvimon.com/platform-guides/pricing-use-cases/bill-for-llm-tokens)
- [Monetizing an AI agent](https://docs.solvimon.com/platform-guides/pricing-use-cases/monetizing-an-ai-agent)
- [Usage-based pricing methods](https://docs.solvimon.com/platform-guides/products-and-pricing/pricing-plans/usage-based-pricing-methods)
- [Nested pricing rules](https://docs.solvimon.com/platform-guides/products-and-pricing/pricing-plans/usage-based-pricing-methods/nested-pricing-rules)
- [Seat-based pricing](https://docs.solvimon.com/platform-guides/products-and-pricing/pricing-plans/per-seat-pricing)
- [Top up pricing](https://docs.solvimon.com/platform-guides/products-and-pricing/pricing-plans/top-up-pricing)
- [Entitlements](https://docs.solvimon.com/platform-guides/products-and-pricing/features-entitlements/entitlements)
- [Designing your meters and events](https://docs.solvimon.com/platform-guides/meter-and-event-design/designing-meters-and-events)
