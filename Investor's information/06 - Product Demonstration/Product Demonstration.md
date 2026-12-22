# Product demonstration and evidence

**VALCRYBI | Sales IQ | Working draft v0.1 | December 21, 2026**

Confidential planning draft. Not an offer of securities; forecasts, planned capabilities and proposed terms are not verified commercial results.

For the full page-by-page user reference, see [Sales IQ Power BI User Guide](../../Applications/Sales%20IQ/Power%20BI%20User%20Guide.md).

## Demo narrative (10–15 minutes)
1. Show branded client-specific overview: reporting date, firm and client name, current and rolling-period sales/GP/margin.
2. Explore customer/item margin range and classifications L1–L4/Unclass. Demonstrate filters.
3. Show extreme margin exceptions and transaction drilldown; negative margin may be valid when cost exceeds sales, not automatically excluded.
4. Pricing Impact Simulator: change target by percentage points; show GP uplift and assumptions. No export from this preliminary tab.
5. Price Sensitivity Analysis: change 5 to 3 points; select elasticity and see projected volume, break-even loss and profit. Clarify elasticity is adjustable not measured.
6. Unclassified Pricing Opportunity: 50% configurable target; preserve higher margins by default. Current prototype dataset reportedly has zero qualifying Unclass transactions; use only approved synthetic demo data for that feature.
7. Proposed Pricing Matrix & Export: live preview → explicitly saved SQL scenario → review current versus proposed price/operator/multiplier → approved-only export. No ERP upload during demo.

## Explanation: what does a margin increase mean?
Gross profit is sales revenue minus cost of goods sold; gross margin is gross profit divided by sales revenue. For an illustrative product selling at $100 with a $75 cost, current gross margin is 25%. At unchanged cost, target margins of 28%, 30% and 32% (increases of 3, 5 and 7 percentage points) imply proposed unit prices of $104.17, $107.14 and $110.29 respectively, before any ERP rounding or volume response. The percentage-point adjustment is a change in margin, not a percentage increase in selling price. Price sensitivity estimates possible volume response using the selected assumptions. The reported historical results below compare each proposed scenario with the baseline; they must not be added together or represented as realized profit. Exact test assumptions must be retrieved from the saved records before external presentation.

## Evidence register (developer-reported, not independently re-run)
| Scenario | Proposed rules | Modeled incremental annual GP |
|---|---:|---:|
| +3 points | 26,236 | $1,422,471.07 |
| +5 points | 26,236 | $2,381,736.44 |
| +7 points | 26,236 | $3,377,839.06 |

Live +5 → +3 change updated Power BI; saved SQL scenario #12 captured selection without re-entry through one-time local command; refresh displayed matching $1,422,471. No actual client approvals or changed pricing. Synthetic 3-row rollback-tested CSV created; Eclipse import schema unverified. Staged updates and permissions remain deployment risks.

## Evidence needed before investor demo
- Obtain documented right to use all historical data and screenshots; redact customer and business identifiers, use synthetic examples where required.
- Capture current screenshots for each tab so deck contains real evidence, not mockups passed off as live.
- Confirm Unclass display without field errors, compare DAX/SQL definitions, verify monthly stats outstanding.
- Re-test source scenarios, data refresh, approved-only export, ERP import mapping in a test environment and legacy simulator exclusion.
- Demonstrate portal/security roadmap separately; no production claims until independently verified.
- Establish pilot success measures: data reconciliation, actual GP uplift vs selection and volume, approval completion, support effort and conversion willingness.
