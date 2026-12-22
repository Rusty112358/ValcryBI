# Sales IQ — Power BI user guide

**VALCRYBI | Working draft v0.2 | December 22, 2026**

For business owners, finance/pricing managers, sales leaders and consulting-firm analysts. Training and onboarding are intended to be included in the subscription.

This guide now follows the actual **saved** `Unclass Logo Check.pbix` report inventory dated December 22, 2026: **26 tabs, 316 visual containers, 89 slicers, no pages marked hidden**. The review inspected saved layout and authoring scripts, not the live interactive model; actual visual rendering, full measures, permissions and unsaved edits remain unverified. The [report atlas](Power%20BI%20Report%20Atlas.html) includes redacted layout diagrams, not screenshots. Download and open the HTML in a browser to view them. The [technical review](Power%20BI%20Technical%20Review.md) contains source evidence, calculation and deployment limitations. This draft is not a client release.

## 1. Getting started

Sales IQ analyzes existing ERP sales, product costs, customer/item masters and pricing information to identify where gross profit may be improved. It is an analysis and decision-support tool; it does not automatically change prices in the client's ERP.

1. Open the authorized report for your business.
2. Verify the consulting firm name/logo, client name and reporting date in the header.
3. Start on the Overview page to establish the baseline.
4. Select filters for the business question. Check that the selected period and applicable exclusions match.
5. Move to the appropriate customer, item, margin, or pricing page.
6. Use the pricing analysis pages to model alternatives before reviewing a proposed matrix.
7. Save a scenario explicitly when ready for review; approved saved records, not a changing preview, are the basis of export.

Consulting firms are intended to manage multiple independently authorized client reports with their own branding. Never rely on a logo or client label alone as a security boundary. Full portal access and multi-tenant authorization must be validated before commercial launch.

### Common filters and navigation

Exact controls vary by page and report version.

| Filter | Purpose |
|---|---|
| Reporting date / period | Establish reporting period, usually latest 12 months where stated |
| Branch | Analyze a location or business unit |
| Region | Group branches where assigned |
| Customer | Select customer/account or authorized customer group |
| CPT | Customer pricing type/group |
| Item | Select a specific stock item/product |
| PPT | Product pricing type/group |
| Vendor | Analyze supplier-associated items |
| Pricing classification | Compare L1, L2, L3, L4 or Unclass where applicable |

Use the filter dropdowns to select values; clear a selection to restore the broader context. Clicking chart marks may filter related visuals, depending on report configuration. Check the active page/report filters when totals differ. Slicer synchronization and visual interactions have not been independently verified; never assume selections carry to another page. Use the reporting date rather than today's calendar date to interpret the latest available data.

### Key measures

| Term | Meaning |
|---|---|
| Sales (xSales) | Extended sales dollars for qualifying transactions |
| Cost (xCost) | Extended cost dollars using the configured cost definition |
| Gross profit (GP) | Sales minus cost |
| Gross margin (%) | Gross profit divided by sales; calculate aggregate margin from total GP / total sales |
| Units | Quantity sold, with appropriate units of measure |
| High / Low margin | Highest/lowest qualifying margin for the displayed customer/item and period, at the report's defined grain |
| Average margin | Weighted aggregate gross margin, not simple average of line percentages, where configured |
| 12-month spread | High minus low margin over the reporting period, expressed in percentage points where defined |
| Price elasticity | Scenario assumption about quantity response to price changes |
| Break-even volume loss | Maximum modeled volume reduction before the proposed price is no more profitable than the baseline, under stated assumptions |

Gross margin is not markup. A $75 cost and $100 price gives $25 GP, 25% gross margin and 33.33% markup. Returns, zero or very small sales, unusual cost entries, and excluded transactions can affect results. A cost exceeding sales can produce a valid negative gross margin. Investigate, rather than automatically treating all negative values as data errors. Exact high/low grain, measure formatting and exclusion rules should be verified against the final model.

### Pricing classifications

| Level | Pricing rule | Example |
|---|---|---|
| L1 | Specific customer and specific item | Customer A / Item 123 |
| L2 | Specific customer and product pricing group | Customer A / PPT X |
| L3 | Customer pricing group and specific item | CPT B / Item 123 |
| L4 | Customer pricing group and product pricing group | CPT B / PPT X |
| Unclass | No applicable classified pricing rule identified under configured logic | Review fallback/default pricing |

A classification is associated with the applicable pricing rule/transaction context, not an immutable attribute of an item: the same item may have different classifications across customers. Preserve precedence, effective dates, branch and ERP-specific basis/operator rules. Where a client provides a usable pricing matrix, classification-aware views are used; otherwise use the basic sales/margin layout and do not infer pricing-matrix matches.


## 2. Saved report pages (in existing order)

Start client demonstrations at Executive Overview or Overview, not the first research tab. Research pages, older prototypes and Blank are documented for completeness; remove or hide them from the client-facing navigation after review. Page status describes the saved definition, not successful runtime acceptance.

### 01 — Cluster Analysis

**Status:** Research / unfinished.

**Purpose:** Research links for designing customer segments.

**What you see:** Research/reference text and branding only. No customer groups or analytical visualization.

**Filters:** No local slicer in saved layout.

**How to use:** Use the references only to plan clustering. No cluster assignments or performance KPIs are displayed.

**Important limitation:** Research only. The heading mentions 12 months of margin. Distinguish this from tab 15.

### 02 — Also Bought

**Status:** Research / unfinished.

**Purpose:** Would help identify products purchased together.

**What you see:** Research/reference text and branding only. No basket analysis, item-pair frequency, support or confidence measure.

**Filters:** No local slicer in saved layout.

**How to use:** There is no basket selection or pair table. Do not infer associations from the page.

**Important limitation:** Contains the same cluster research links as tab 01. No co-purchase analysis.

### 03 — Monthly Margins

**Status:** Incomplete / reconcile.

**Purpose:** Compare profitability across months and customer pricing groups.

**What you see:** Customer-by-month and matrix-level gross margin matrix; CPT sales, cost, GP and GM table.

**Filters:** No local slicer in saved layout.

**How to use:** Read customer GM by matrix level and month. Compare CPT sales and cost with GP. A falling rate can coexist with higher GP when sales grow.

**Important limitation:** An author note asks for high, low and average. No dedicated trio is bound.

### 04 — Forecast Margins

**Status:** Research / unfinished.

**Purpose:** Intended to forecast profitability.

**What you see:** No forecast chart, assumptions, prediction or future period is bound.

**Filters:** No local slicer in saved layout.

**How to use:** Check the refresh label only. No forecast period or predictive measure is bound.

**Important limitation:** Two refresh cards and a firm card. No analytical content.

### 05 — Profit/Losss

**Status:** Research / unfinished.

**Purpose:** Intended to summarize earnings.

**What you see:** No P&L results or operating expense measures. This is not a financial statement.

**Filters:** No local slicer in saved layout.

**How to use:** Do not infer net income from this template. GP excludes operating expenses.

**Important limitation:** Caption is spelled Profit/Losss. Only branding, refresh and a margin heading are present.

### 06 — Executive Overview

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Compare sales growth against costs and customer reach.

**What you see:** Gross sales, GP and gross margin cards; active and total customers; master and sold items, distinct invoices, units; monthly sales and cost line chart.

**Filters:** Industry; Exclusions; Date Range; Branch

**How to use:** Set dates, exclusions, industry and branch. Compare sales and cost lines. The gap approximates GP when the cost basis matches. Check distinct buyers against master counts.

**Important limitation:** The gross margin card uses the item master measure. Check its filter context against transaction totals.

### 07 — Exec Customer & Items

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Identify which accounts and products explain executive totals.

**What you see:** Total sales, GP, profit margin, customer/item counts and monthly sales/cost lines; separate customer and item ranking/detail tables.

**Filters:** Industry; Exclusion; Date Range; Branch

**How to use:** Choose a branch and time period. Sort both detail tables by GP. Compare ranks with sales and check the monthly trend.

**Important limitation:** An explicit interaction override links Items Sales to Total Sales. Do not assume a row selection changes the headline.

### 08 — Overview

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Size the active business and compare it with the available customer and item base.

**What you see:** Total sales, active and total customers, total items, unique items sold, quantity and invoice count; customer and item detail; stacked sales area chart.

**Filters:** Industry; Exclusion; Date Range

**How to use:** Set date, industry and exclusion state. Compare distinct buyers with customer master rows. Compare sold items with the item master. Use each series value in the stacked area chart, not stack height, for sales.

**Important limitation:** Item table interactions with three totals are overridden. No direct branch or region slicer appears here.

### 09 — Customers

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Find large accounts with poor returns or inconsistent exclusion treatment.

**What you see:** Customer detail and sales totals; customer exclusions, last transaction and month activity; purchase mix and profitability.

**Filters:** Exclusion; Date Range; Industry; Branch

**How to use:** Choose a branch, industry and period. Sort by sales, then review GP, last transaction and exclusion flags. Compare purchase mix with the month chart.

**Important limitation:** Customer master flags and transaction exclusion are separate fields. Their precedence requires model validation.

### 10 — Items

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Spot high-volume products with weak margins.

**What you see:** Item sales and item group detail, sales/margin and month activity; compare high-volume products with low GP.

**Filters:** Exclusion; Date Range

**How to use:** Set the invoice dates and exclusion state. Compare item grouping, item sales and monthly activity. Check margins before treating volume as value.

**Important limitation:** Two views share the Items Sales title. No vendor or PPT slicer is bound on this tab.

### 11 — Branch

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Compare locations using customer activity and profitability.

**What you see:** Branch-level buyer and invoice counts, sales and customer purchases; compare customer concentration across locations.

**Filters:** No local slicer in saved layout.

**How to use:** Compare branch invoice and buyer counts with sales, then inspect customer purchases. Concentration in one buyer may explain a branch result.

**Important limitation:** No local date or branch slicer. Verify the reporting period before comparing with executive tabs.

### 12 — Monthly Stat

**Status:** Incomplete / reconcile.

**Purpose:** Reconcile the effect of cleaning sales, removing noncustomer activity and applying business exclusions.

**What you see:** Three monthly tables with sales, cost, GP, margin and distinct invoice counts. Intended stages are cleaning, noncustomer removal and business exclusions; current field bindings do not establish different stages.

**Filters:** No local slicer in saved layout.

**How to use:** Compare the same month in all three tables. Reconcile distinct invoices, sales, GP and margin. Identical results cannot establish that exclusions had no effect.

**Important limitation:** All three use tblEligibleData with the same bindings. No separate filter was found. The description mentions 24 months and successive exclusions. Treat that reconciliation as unresolved.

### 13 — Overall Margins

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Compare margin mix by transaction, invoice, customer, product and pricing group.

**What you see:** Margin distribution summaries by transaction, invoice, customer, product and pricing group. Compare sales and GP share; line counts and unique invoice counts differ.

**Filters:** No local slicer in saved layout.

**How to use:** Compare sales share with GP share. Check counts carefully because nonblank lines and distinct invoices measure different things. Avoid adding overlapping summaries.

**Important limitation:** The customer type title contains “Proudct” and references industry and PPT. Check intended CPT mapping. No explicit rolling date slicer.

### 14 — Blank

**Status:** Author template.

**Purpose:** Provide a page template for report authors.

**What you see:** Firm branding, report heading and refresh metadata only. Template for report authors; do not use for analysis.

**Filters:** No local slicer in saved layout.

**How to use:** Use as a layout reference only. There is no operational KPI to interpret.

**Important limitation:** No hidden flag. The guide calls this administrator-only. A firm field and image do not establish dynamic logo switching or access control.

### 15 — Cluster Analysis

**Status:** Incomplete / reconcile.

**Purpose:** Explore customer clusters and sales concentration.

**What you see:** Customer matrix and sales by cluster; unbound KPI, aggregated cluster label and distinct quantity count rather than total units.

**Filters:** No local slicer in saved layout.

**How to use:** Expand the matrix where available and compare sales by customer. The quantity field counts distinct quantities, not total units.

**Important limitation:** The KPI lacks a query or field assignment. The cluster label is aggregated. Confirm the intended cluster and quantity definitions.

### 16 — Pricing Matrix

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Review margin ranges for customer and item combinations by price level.

**What you see:** Customer/item detail with high, low, average, spread and applied classification; monthly simple mean of transaction margin percentages.

**Filters:** AppliedPriceLevel

**How to use:** Select one applied level, then compare high, low and average values with the month chart. Check a wide spread against individual sales.

**Important limitation:** The line aggregates GrossMarginPct by arithmetic mean. A weighted rate can differ materially. This is distinct from saved proposals.

### 17 — Margin Opportunity

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Prioritize accounts with volatile margins and large sales exposure.

**What you see:** Customer/item margin range table; average margin against sales scatter plot; monthly simple mean of margin percentages.

**Filters:** No local slicer in saved layout.

**How to use:** Compare the scatter plot with the detail table. Look at monthly movements before reviewing high-sales, low-average accounts.

**Important limitation:** The heading says No Matrix. No explicit unmatched-rule filter is evident in page filters. The trend averages percentages.

### 18 — Customer / Item Margin

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Investigate margin volatility over a customer and item hierarchy.

**What you see:** High, weighted average, low and spread KPIs; monthly high/low/weighted trend; customer scatter, hierarchical customer/item detail and sparkline.

**Filters:** CPT; PPT; Branch; Cust Name; Item Number; Year

**How to use:** Choose year, branch, CPT and PPT, then narrow to one customer and item. Inspect the trend, sparkline and spread together.

**Important limitation:** The singular tab has a year selector and older measures. Confirm how the selected year intersects the rolling period.

### 19 — Prototype 2 - Pricing

**Status:** Prototype.

**Purpose:** Investigate whether pricing level explains variance in returns.

**What you see:** Pricing-level customer/item matrix with sales/cost/GP, high/average/low/spread and sparkline; monthly trend, scatter and range KPIs.

**Filters:** CPT; Pricing Level; Branch; Cust Name; Item Number

**How to use:** Choose a level and branch. Compare the customer and item matrix with monthly high and low lines. Inspect sales behind the largest spreads.

**Important limitation:** Prototype. Scatter includes a positive-cost condition. Check whether the other visuals use the same population.

### 20 — Customer / Item Margins

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Prioritize customer and item reviews by annual sales and spread.

**What you see:** Revised rolling 12-month high/weighted/low/spread KPIs; monthly trends, sales vs spread scatter, customer/item matrix.

**Filters:** CPT; PPT; Branch; Cust Name; Item Number

**How to use:** Filter to one group, then use the month chart to distinguish one unusual month from repeated variation. Read the matrix for the corresponding sales base.

**Important limitation:** The rolling measures use the latest invoice as anchor. An incomplete latest month may differ from a complete 12-month comparison.

### 21 — Customer / Item Margins - Pricing

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Compare annual spread and sales concentration by applied level.

**What you see:** Revised rolling 12-month range KPIs; column comparison by pricing class; customer and class scatter, detail by customer/item/applied level.

**Filters:** CPT; Pricing Level; Branch; Cust Name; Item Number

**How to use:** Start with one class. Compare weighted margin with extremes, then inspect the largest high-spread customers and underlying item rows.

**Important limitation:** The scatter has a positive-cost filter and a saved customer/level exclusion. Values are withheld. Reconcile the chart population with the matrix.

### 22 — Margin Exceptions

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Locate losses and exceptional transactions before considering price changes.

**What you see:** Negative GP, loss-making sales, affected customers/items and exception-line count; item/customer GP loss rankings; monthly loss trend and transaction detail with invoice, quantity, unit sell/cost, extended sales/cost, GP, margin and classification.

**Filters:** Exclusion Status; Exception Type; Customer Name; Pricing Classification; Item Number

**How to use:** Select exception type and inclusion status. Trace loss leaders to line ID, quantity, sale and cost. A high rate can indicate an understated cost. Confirm credits separately.

**Important limitation:** Excluded review takes priority over other labels. Exception count is a count of rows, not unique invoices. See calculation notes.

### 23 — Pricing Impact Simulator

**Status:** Exploratory only.

**Purpose:** Compare two manual assumptions before a pricing review.

**What you see:** Current sales, margin, GP and A/B additional GP; annual GP comparison and cumulative gain; CPT/PPT detail plus GP growth, break-even loss and flags.

**Filters:** Pricing class; Branch; Region; CPT; PPT; Customer; Item; Vendor ID; Scenario A   •   Margin points; Scenario B   •   Margin points; Sales volume change (%); Unit cost change (%)

**How to use:** Use the same classification and business filters for A and B. Vary uplift while holding cost and volume constant. Compare GP, cumulative gain and break-even loss. Do not add alternative scenarios.

**Important limitation:** Exploratory only. A caption warns of missing PPT and vendor IDs and undefined regions. The saved script accepts a wider source list than policy.

### 24 — Price Sensitivity Analysis

**Status:** Saved analytical layout; runtime not verified.

**Purpose:** Estimate whether a price change can support the assumed demand loss.

**What you see:** Current GP, price increase, modeled volume loss, additional annual GP and break-even loss; compare elasticity assumptions and CPT/PPT gains versus volume loss; flagged detail for each customer/item.

**Filters:** Branch; Region; Customer; CPT; Item ID; PPT; Vendor; Pricing class; Margin increase (percentage points); Price elasticity assumption; Unit cost change

**How to use:** Select one class. Compare 5 then 3 points with the same scope, elasticity and cost. Compare modeled loss with break-even, then inspect flagged customer and item rows. A positive total can conceal losing pairs.

**Important limitation:** The source page recalculates. Saving requires a separate listener. No automatic SQL persistence is demonstrated by the slicer itself.

### 25 — Unclassified Pricing Opportunity

**Status:** Test sample only.

**Purpose:** Estimate the potential return from a margin floor for uncovered pairs.

**What you see:** Sales, current GP and margin, projected GP and additional GP; current/projected GP chart, cumulative gain, top 10 CPT/PPT opportunities; detail includes proposed economics, break-even loss and invalid cost rows.

**Filters:** Branch; Region; Customer; CPT; Item; PPT; Vendor; Target margin (%); Preserve higher margins; Volume change (%); Unit cost change (%)

**How to use:** Read the test label first. Compare the target with current margin and keep higher margins when evaluating a floor. Check invalid costs and confirm no rule applies before recommending new coverage.

**Important limitation:** The saved heading says TEST • 5% of L4. Sample pairs are not proof of real coverage gaps. SQL and this test population can differ.

### 26 — Proposed Pricing Matrix & Export

**Status:** Saved-scenario prototype; export gated.

**Purpose:** Review saved rule changes, release status and modeled profit.

**What you see:** Proposed, modified, new, requires-review and approved record counts plus additional GP; current/projected GP, GP by class and counts by status; ERP rule detail includes current/proposed value, margin and price, basis/operator, scope, dates, reason, ID and approval status.

**Filters:** Saved scenario; Pricing class; Record status; Approval status; Branch; Region; Customer; CPT; Item; PPT; Vendor

**How to use:** Select one saved version and narrow by status. Inspect proposal ID, basis, operator, value, price, dates and reason. Blue marks a change, orange requires review and red indicates negative projected GP. Aggregate rule totals once.

**Important limitation:** The page binds saved data. There is no live source switch, save, approval or ERP action button. The text directs users to a separate utility. See release findings.

## 3. Interpreting margin and pricing measures

- Weighted margin = total GP divided by total sales. A $100 sale costing $75 and a $900 sale costing $810 yield $115 GP on $1,000 sales: 11.5% weighted margin, versus 17.5% arithmetic mean. Pages 16 and 17 display an arithmetic average on monthly lines; the revised pages 20–21 reference a rolling weighted measure family. The exact grain of high and low still requires live measure verification.
- A margin spread is high less low, in percentage points when both are percent rates. A negative margin can be mathematically valid when cost exceeds sales; tiny sales denominators can create unusually large spreads. Check quantity, price, cost and exclusions before recommending any price correction.
- Margin Exceptions uses a latest-12-month review, including nonpositive sales/cost, excluded records, negative GP/margin or margin at least 80%. An exception is a line, not a unique invoice. Excluded status takes priority. Negative GP is signed; GP loss is its positive magnitude. High margin is a signal to investigate, not proof of bad data.
- The saved source pages have different eligibility rules. Do not assume all historical pages exclude returns, zero cost rows or the same customers. Verify whether the most recent month is complete.

## 4. Pricing scenario workflow

### Exploratory comparison (page 23)
Choose a pricing class, scope and two margin increases. The saved scenario values are 3 and 10 points; saved volume change is -1% and cost change 0%. These are saved selections, not guaranteed defaults. Both scenarios share the manual volume and cost adjustments. A/B are alternatives, not gains that may be added together. This page is not an authorized release source.

### Price Sensitivity Analysis (page 24)
1. Choose class and scope; specify desired margin increase in percentage points. A 25% starting margin plus 5 points gives a 30% target.
2. Choose the demand-response assumption (price elasticity) and cost change. Elasticity of -0.5 models approximately a 0.5% quantity decrease for each 1% relative price increase, using the implemented linear approximation.
3. Review projected price increase, modeled loss, additional annual GP and break-even volume loss. Inspect loss-making detail even when total GP rises.
4. Try alternative assumptions before selecting a scenario. The saved report shows L4, 3 points, -0.5 elasticity and zero cost change.

**Illustrative example:** at $100 price, $75 cost and 100 units, a 5-point increase targets 30% margin and implies a price of about $107.14. Under elasticity -0.5 and unchanged costs, volume becomes about 96.43 units and additional GP is approximately $599.49. Three points yields a 28% target, about $104.17 and $355.90 additional GP. The calculation uses unrounded prices and fractional modeled volume. These are assumptions, not predicted client behavior.

Previously reported historical tests generated 26,236 proposed rules each at +3, +5 and +7 margin points, with incremental GP of approximately $1.422M, $2.382M and $3.378M respectively. These were modeled scenarios, not realized client profit, and no persistent approvals were recorded.

### Unclassified Pricing Opportunity (page 25)
**Test-data warning:** the current page explicitly uses selected L4 customer/item pairs targeting 5% of L4 transaction rows as a demonstration sample. It is not evidence of real unclassified transactions. Do not save/release prices for those test pairs as genuine uncovered items.

For a genuine uncovered population, start with the intended 50% target and Preserve higher margins enabled. At a 50% gross margin, price is twice adjusted unit cost; this is distinct from a 50% markup. Review volume assumptions and invalid-cost exclusions. The intended workflow uses actual unmatched matrix rules; SQL and a test preview may return different records.

### From scenario to saved pricing matrix (page 26)
1. Review the chosen parameters on page 24 or the genuine-data version of page 25.
2. Use the separate authorized scenario-save utility/listener. Changing a slicer or saving the PBIX alone does not establish that a SQL scenario was captured. Previous prototype testing captured a 3-point scenario with a listener, then refreshed the matrix.
3. Refresh the saved matrix and select the saved version in page 26. There is no independent live source switch or save/approval/export button on that page.
4. Compare **current** versus **proposed** price, operator/value, margin and GP. Margin change is in percentage points. The blue, orange and red indicators identify changes, review needs and negative projected GP respectively, per saved legend. Inspect rule basis, branch, selling units, break quantities, scope, effective dates and conflicts. Do not sum overlapping scope totals.
5. Obtain formal approval through the authorized workflow. New/modified records are not automatically approved. As of the review, the deployment of staged approval/export source restrictions was unverified.
6. Only approved eligible records from permitted sources should enter a client ERP import. Verify installation of the source restriction before enabling export. The separate utility generates a review workbook and draft CSV; an empty export may be correct if no rule is approved.

The Eclipse import format has not been verified. Never use the prototype draft CSV to update a production ERP. No customer prices were changed during this review.

## 5. Troubleshooting and client release

| Issue | Action |
|---|---|
| Numbers disagree between pages | Match date, scope, aggregation and exclusions; verify visual filters and interactions. |
| Blank chart | Check qualifying transactions and slicer selections. A field error or broken binding is different from no data. |
| Unclass example shows amounts | Check for the L4 test label; do not mistake sample records for uncovered pricing. |
| New sensitivity selection does not change the matrix | Capture a new saved scenario via authorized utility, refresh and select its version. |
| ERP CSV has headers only | Check eligible approvals and selected saved scenario; do not bypass approval. |
| Header branding incorrect | Check client/firm setup and authorized report; a logo is not access control. |

Before external release: capture native-resolution redacted screenshots of all pages, validate model calculations and filtering, verify renderer/interactions, resolve Monthly Stat reconciliation, verify deployment and ERP import format, test consulting-firm tenant isolation and dynamic branding, then hide/remove research and template pages where appropriate. Client portal is not yet developed.

**Version history:** v0.1 documented intended page set; v0.2 reconciles the actual saved 26-page inventory and incorporates the technical review. Version 1.0 remains pending native screenshots and live validation.
