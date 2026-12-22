# Five-year financial plan

**VALCRYBI | Sales IQ | Working draft v0.1 | December 21, 2026**

Confidential planning draft. Not an offer of securities; forecasts, planned capabilities and proposed terms are not verified commercial results.

## Agreed baseline
$1m investor equity at model start; no debt or grants. Year 1 no paying clients. Standard $6,000 per month; assume full-list direct billing in base, linear net active-client growth within each year, no churn beyond net targets, collection in same month. Year-end active counts 0/5/15/30/50. No onboarding, add-on or pilot revenue. Partner discount impact is a separate sensitivity. Model uses USD, not accounting statements.

| Year | Year-end clients | Avg. paying | Revenue | Known expenses | Operating result | Year-end ARR |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | $0 | $514,000 | -$514,000 | $0 |
| 2 | 5 | 2.5 | $180,000 | $514,000 | -$334,000 | $360,000 |
| 3 | 15 | 10 | $720,000 | $514,600 | $205,400 | $1,080,000 |
| 4 | 30 | 22.5 | $1,620,000 | $516,000 | $1,104,000 | $2,160,000 |
| 5 | 50 | 40 | $2,880,000 | $518,200 | $2,361,800 | $3,600,000 |
| Total | 50 at Year 5 | — | $5,400,000 | $2,576,800 | $2,823,200 | — |

Operating result is before all unquantified costs, tax, discounts, growth in staffing and capital needs. ARR is the annualized year-end subscription run rate, not recognized annual revenue.

## Known expense assumptions
| Expense | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| CTO compensation | 200,000 | 200,000 | 200,000 | 200,000 | 200,000 |
| CEO compensation | 100,000 | 100,000 | 100,000 | 100,000 | 100,000 |
| Chris (20h/week × $75 × 52) | 78,000 | 78,000 | 78,000 | 78,000 | 78,000 |
| Development (50h/week × $50 × 52) | 130,000 | 130,000 | 130,000 | 130,000 | 130,000 |
| Microsoft/Azure planning allowance | 1,200 | 1,200 | 1,800 | 3,200 | 5,400 |
| AI services | 4,800 | 4,800 | 4,800 | 4,800 | 4,800 |
| Known costs | 514,000 | 514,000 | 514,600 | 516,000 | 518,200 |

Microsoft allowance $100/month for first 10 clients (including Year 1 minimum), plus $100 per additional block of 10; annual budget approximates client distribution, with monthly expense spread evenly per year for the cash model. AI $400/month for ChatGPT/Claude is an assumption, not validated commercial API/embedding cost. No compensation escalation or new personnel in long-range baseline; actual scaling must be included before final investor diligence.

## Costs identified but not budgeted individually
Startup/setup, training, infrastructure upgrades, software rental beyond stated licenses, hardware, legal and contract reviews, payroll burdens/benefits, insurance, accounting, cybersecurity, marketing/advertising, working capital and support. $229k contingency reserve in initial 18-month plan is not necessarily expense and must not be double counted. Quantify all recurring and one-time items before commercial release.

## Monthly cash flow and funding sensitivity
Model has 60 monthly periods. Average client-months interpolate linearly between year-end targets (fractional clients are modeling weights). Baseline corresponds to the above annual totals. Cash at year-end:

| Year | Known costs only | Full $229k reserve spend in months 1–18 |
|---|---:|---:|
| 1 | $486,000 | $333,333 |
| 2 | $152,000 | -$77,000 |
| 3 | $357,400 | $128,400 |
| 4 | $1,461,400 | $1,232,400 |
| 5 | $3,823,200 | $3,594,200 |

In reserve-spending stress, cash first falls below zero at month 20 and reaches a low of **−$93,150 at month 27**. Known-cost-only trough is $135,850 at month 27. Ending Year 2 with −$77k in the stress case understates the maximum gap. Cash at risk for startup expense, licensing, compensation and customer conversion delays; $1m **is the ask, not proof it is sufficient**. Mitigation: stage expenditures and reserve draw, agree compensation timing/contractor ramp based on pilot milestones, validate actual costs and conversion; consider additional equity only if needed. Do not rely on grants.

At 10% blended subscription discount, annual revenue is 90% of base; at 20%, 80%. Actual partner mix and onboarding limits TBD. Example Year 3 revenue $648k at 10%, leaving $133.4k over known expenses, not net profit. No discount sensitivity is built into approved full-price baseline.

## Approved visualization
Use diverging stacked bars (revenue above zero, CTO/CEO/Chris/contractors/software below zero) and orange net-result line. Label years and dollar amounts, include client-count data table. Distinguish future unknown costs from actual expenses; no bars assigned to unquantified categories.

![Five-year modeled operating results](Five-Year%20Operating%20Results.svg)

## Supporting files
- [Monthly cash-flow CSV](Monthly%20Cash%20Flow.csv) — spreadsheet-importable, monthly fractional-client model.
- [Python model](financial_model.py) — standard-library script regenerates monthly and summary figures with optional blended discount and reserve-spend sensitivity; it does not write to client data systems.
