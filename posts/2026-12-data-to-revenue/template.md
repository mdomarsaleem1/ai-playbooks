# AI initiative lifecycle review: a worked example

> The retailer, its programs and every figure in this file are invented. The survey finding is real and sourced at the end.

This template reviews one AI initiative across its whole lifecycle, the way a disciplined investment committee would: the answer first, then each stage with a grade, then the decision to scale, fix or stop. It follows the four moves in the post *Why most AI gains never reach the P&L*, with a fifth stage for the portfolio decision.

**How to use it.** Replace the retailer's figures with your own initiative, stage by stage, in the order shown. Each section opens with a short template note in italics that says what the stage must answer; delete those notes once the section is filled. A stage that cannot be filled is the finding, because it shows where the initiative will stall.

**The initiative (fictional).** Lakeshore Goods, an invented national retailer, runs twelve major campaigns a year for twenty million loyalty members. Four million of them receive the same offer each time, and two percent buy. The marketing team proposes a propensity model that decides which members get which offer. A second proposal, a model for the personal-stylist service, appears in stage 5 as the contrast case.

## Summary

*Template note: one paragraph on whether the initiative should be funded, then exactly three issues in order of urgency, each with its number. Someone who reads only this section should know the decision and its condition.*

The propensity model earns funding: it moves one clear P&L line, its P&L Leverage is about 20, and a holdout can prove the return within three campaigns. The decision is to fund the build and scale only after the holdout confirms a relative lift of at least 8 percent.

The first issue is attribution. Marketing and the CRM team both plan to report the same incremental revenue, which would count each dollar twice. One owner has to be named before the first campaign.

The second issue is production readiness. Monitoring, fallback and a named owner are planned, but drift detection is not, and a model that drifts silently will erode the lift without anyone noticing.

The third issue is the holdout cost. Holding out 5 percent of members gives up about $51,000 of revenue per campaign at the expected lift, which buys the evidence needed to scale a $12 million opportunity. That trade has to be agreed in advance, so nobody cancels the holdout after one good campaign.

## 1. Lifecycle scorecard

*Template note: one row per stage, with a grade and the single fact that earns it, plus the gate the initiative must pass before the next stage. This is the page most readers will act on, so it comes first.*

| Stage | Grade | Why | Gate to pass |
| --- | --- | --- | --- |
| 1. Money | A | Moves campaign conversion, one node of the revenue tree, with a clear data advantage in purchase history | Maps to one P&L node with a named owner |
| 2. Math | A | About $12.2M a year of added revenue against a $0.6M build and run cost, a P&L Leverage of about 20 | Leverage of at least 10 |
| 3. Machine | B minus | Latency, monitoring, fallback and an owner are designed in; drift detection is missing | Every production item has an owner and a date |
| 4. Measure | B | A 5 percent holdout is planned; attribution between two teams is unsettled | Holdout and single attribution owner agreed before launch |
| 5. Portfolio | Pending | Scale, fix or stop thresholds are set; the decision waits on three campaigns of results | Holdout result against preset thresholds |

## 2. Money: locate the profit pool

*Template note: name the one P&L line the initiative moves, the node of the profit tree it sits on, the data advantage that makes it possible and the owner of the line. An initiative that maps to no node is research, not an investment.*

| Question | Answer |
| --- | --- |
| P&L line | Revenue from loyalty campaigns |
| Node of the profit tree | Revenue, then more customers buying, then campaign conversion of existing members |
| Data advantage | Five years of purchase and browsing history that shows which members respond to which product, channel and contact frequency |
| Decision the model changes | Which members receive which offer in each of the twelve campaigns |
| Owner of the P&L line | Vice president of loyalty marketing |

## 3. Math: size the opportunity before building

*Template note: show the baseline rate, the addressable volume, a realistic improvement and the unit economics, then divide the annual benefit by the full cost to build and run the system. That ratio is the P&L Leverage. Ten is a sensible starting bar; below three the initiative is a technology project with limited financial return.*

| Input | Value | Source |
| --- | --- | --- |
| Members reached per campaign | 4,000,000 | CRM campaign log |
| Baseline conversion | 2 percent | Last twelve campaigns |
| Average order | $85 | Sales ledger |
| Expected relative lift | 15 percent | Planning estimate, 60 percent confidence |
| Campaigns per year | 12 | Marketing calendar |
| Added buyers per campaign | 12,000 | 4,000,000 × 2% × 15% |
| Added revenue per year | $12.2M | 12,000 × $85 × 12 |
| Full cost to build and run, first year | $0.6M | Build estimate plus one year of running cost |
| **P&L Leverage** | **About 20** | $12.2M ÷ $0.6M |

The 15 percent lift is the input most likely to be optimistic. At half that lift the leverage is still about 10, so the initiative clears the bar even if the estimate is wrong by a factor of two.

## 4. Machine: design for production from the start

*Template note: list what the system needs to run reliably inside the business, with an owner and a date for each item. A demonstration proves the concept, not the business case, so the build is approved only when this list is complete.*

| Production item | Status | Owner | Date |
| --- | --- | --- | --- |
| Scoring latency within the campaign build window | Designed | Data engineering lead | Before campaign 1 |
| Monitoring of score distribution and campaign results | Designed | Analytics lead | Before campaign 1 |
| Fallback to the current offer rules if scoring fails | Designed | CRM platform lead | Before campaign 1 |
| Drift detection and a retraining trigger | **Missing** | To be named | Before campaign 3 |
| Named business owner of the model's decisions | Named | Vice president of loyalty marketing | Done |
| Fit with the campaign workflow and approval controls | Reviewed | Campaign operations | Done |

## 5. Measure: prove the financial return

*Template note: design the test before launch. State the holdout size, the metric, the smallest lift the test can detect, how long it runs, what the holdout costs and who alone reports the result.*

| Design choice | Value |
| --- | --- |
| Holdout | 5 percent of members per campaign (200,000) keep the current offer rules |
| Metric | Conversion and revenue per member, holdout against treated |
| Smallest detectable relative lift | About 4.5 percent per campaign, at 80 percent power and 5 percent significance |
| Duration before the scale decision | Three campaigns |
| Revenue given up by holding out | About $51,000 per campaign at the expected lift |
| Single owner of attribution | **Unsettled**: marketing and CRM both claim it |

A 2 percent holdout gives up less revenue (about $20,000 per campaign) but can only detect lifts above about 7 percent, which is too close to the stop threshold to separate a weak model from a failed one.

## 6. Portfolio: scale, fix or stop

*Template note: set the thresholds before any results arrive, so momentum cannot make the decision. Show the initiative beside at least one other proposal, because a portfolio decision is a comparison.*

| Result after three campaigns | Decision |
| --- | --- |
| Relative lift of 8 percent or more, significant at 95 percent | Scale to all campaigns and fund drift detection |
| Lift between 4 and 8 percent | Fix: revisit features and offer design, rerun for three campaigns |
| Lift below 4 percent | Stop and return the remaining budget |

| Proposal | Annual benefit | Cost | P&L Leverage | Decision |
| --- | --- | --- | --- | --- |
| Loyalty propensity model | $12.2M | $0.6M | About 20 | Fund, then scale on the holdout result |
| Personal-stylist model (30,000 clients, 12 percent conversion, 5 percent relative lift) | About $0.18M | $0.6M | About 0.3 | Do not build at this cost; run a focused test only if the model sees patterns the stylists miss |

The stopping point for the loyalty model is the 4 percent threshold above, and the initiative returns for a node check every quarter: if the P&L line it moves stops mattering, the model stops too.

## 7. Steelman: the strongest case against funding

*Template note: make the best argument against the decision, then say whether it holds.*

The strongest case against the build is that the campaign team can capture much of the lift with simpler segmentation rules at almost no cost, which would shrink the model's incremental value. The case does not hold for the funding decision, because the holdout measures the model against the current rules, so the test itself answers the question. It does argue for adding a rules-based segment as a second comparison arm in the first campaign.

## 8. Assumptions and estimates

*Template note: list every estimate, so the reader can challenge the review line by line.*

- The 15 percent relative lift is a planning estimate at 60 percent confidence.
- The $0.6M cost combines a build estimate and one year of running cost, at 70 percent confidence.
- Average order value is assumed constant across treated and holdout members.
- The smallest detectable lift assumes a 2 percent baseline conversion and independent members.

## Sources

- McKinsey, *The state of AI in 2026: On the road to ROI* (August 2026), survey of 1,719 respondents: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai

---

*Lakeshore Goods, its programs and every figure in this example are fictional. This is education, not advice for any specific company.*
