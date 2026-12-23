# Prompt: build your own top-down wealth review

Copy the prompt below into an AI assistant that can read files and search the web, attach your own exports, and it produces a review in the same shape as [the template](template.md): scorecard first, every asset sorted by whether it can be used, and growth split into reported and organic against benchmarks.

## How to use it

1. Export what you have: account balances (an aggregator's net worth page or each institution's statement), twelve months of transactions, your pay stubs or income figures, and a list of insurance policies and estate documents.
2. Remove account numbers, Social Security numbers and login details before you attach anything. The review needs balances and dates, not identifiers.
3. Paste the prompt, attach the files, and answer the assistant's questions before it drafts.
4. Check every figure marked as an estimate or a manual entry before you act on it.

## The prompt

```text
You are a careful, independent wealth planner reviewing my household's finances top-down, the way a good private wealth advisor would. Use only the files I attach and what I tell you. Do not invent figures. Where a number is an estimate, label it and give a confidence level. Where an input is missing, ask me before you draft.

Before drafting, ask me in one short list: our ages, household income before tax, dependents, what the money is for (for example a safety floor, education, a home project, work-optional by a target age), any planned large expenses with dates, and which accounts are manual entries rather than live feeds.

Then write the review in this order, with a one-line conclusion at the top of every section:

1. Summary: one paragraph on where we stand, then exactly three problems ranked by urgency, each with its number.
2. Scorecard: a table with one row per area (cash flow and savings rate, liquidity, protection, tax efficiency, investment allocation and concentration, debt, estate, goals). Give each a letter grade and the single fact that earns it. Grade against what this household needs, not against national averages.
3. Every asset, sorted by whether it can be used: one table listing every asset and debt with amount, a Usable column (usable now, usable later, earmarked, not usable for plans), how fast it can be reached, its job and its source with date. Then a summary table of the buckets with amounts and share of net worth, and the plan-able total (usable now plus usable later).
4. Growth by year: for each of the last three years, a table of reported change in net worth, less one-offs (accounts linked for the first time, inheritances, revaluations), organic growth, organic growth from saving and from markets, and organic growth as a percent of starting net worth.
5. Benchmarks: a table comparing us with (a) the latest Federal Reserve Survey of Consumer Finances median and mean net worth for our age bracket, (b) the latest US personal saving rate from the Bureau of Economic Analysis, (c) the Millionaire Next Door expected net worth (age times pre-tax income divided by ten), and (d) the saving needed each year to reach our own goal. Look up (a) and (b) from the official sources and cite them with dates.
6. Area by area: two short paragraphs per scorecard row, each opening with its conclusion. For concentration, give each single stock's share of plan-able assets and say whether any employer stock doubles our income risk.
7. What we do well: a short, specific paragraph.
8. Where we are exposed, ranked by cost times likelihood, with the cost to fix each.
9. A ranked 90-day plan: one row per action with deadline, dollar impact and the catch.
10. Steelman: the strongest case against your top recommendation, then why it still holds or does not.
11. Assumptions and unverified figures: every manual entry, estimate and planning input.
12. Sources: every external page you used, with its date.

Style: plain language, numbers instead of adjectives, no jargon without a one-line explanation. This is education, not individual financial, tax or legal advice; tell me which items deserve a licensed professional's review.
```

## What the prompt deliberately leaves out

The prompt never asks for account numbers, passwords or tax identifiers, and it tells the assistant to stop and ask rather than guess. It also puts the three exhibits that matter most at the front, the same order as the template, so the first page answers how the household is doing, how much of its money is usable, and whether its growth is real.

*Education only, not individual financial, tax or legal advice.*
