# Sales IQ — Power BI user guide

**VALCRYBI | Draft v0.1 | December 22, 2026**

Audience: wholesale distribution owners, finance and pricing managers, sales leaders, consulting-firm analysts and authorized client administrators.

This guide describes the Sales IQ Power BI prototype and the intended end-user workflow. It is based on the report pages and controls documented during development, not an inspection of the latest local PBIX. Some page captions and control labels are working names; verify the final report inventory and add approved screenshots before distributing to clients. The client portal has not been started; saved-scenario operations currently use a local prototype command and ERP import compatibility is unverified.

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

Use the filter dropdowns to select values; clear a selection to restore the broader context. Clicking chart marks may filter related visuals, depending on report configuration. Check the active page/report filters when totals differ. Some slicers are synchronized across specific pricing pages; never assume every filter is synchronized. Use the reporting date rather than today's calendar date to interpret the latest available data.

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
| ARR | Annual recurring revenue for subscription modeling; not a client-report sales measure |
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

## 2. Page-by-page reference

This inventory covers the report pages worked on during the project. Earlier customer/item analysis captions may differ in the saved report. The pricing section's intended order is Pricing Impact Simulator → Price Sensitivity Analysis → Unclassified Pricing Opportunity → Proposed Pricing Matrix & Export.

### Overview — sales performance at a glance

**Purpose:** establish the business baseline before investigating specific customers, items or pricing opportunities.

**What to review:** sales, costs, gross profit, overall weighted margin, unique invoices, customer counts, item counts and quantities sold where shown. Active customers are determined by the selected period, not permanent deletion/inactivation from the master.

**How to use:** check client and reporting date, apply branch/region and exclusion selections, review headline KPIs, then move to customer, item or margin pages. When comparing figures, confirm the same time window, cost basis and exclusions. Counts of unique invoices differ from invoice line counts.

### Overall Margin — profitability overview

**Purpose:** understand aggregate gross profitability and evaluate margin distribution or comparisons displayed in the report.

**How to use:** select the scope and compare sales, cost, GP and margin. Margin should be calculated as total GP divided by total sales. A group with many small low-margin transactions may have a different effect from a few large losses; use dollar GP as well as percentage margin. The user reported the overall-margin fix completed. Exact latest chart captions are pending PBIX inspection.

### Monthly Stat — monthly trends

**Purpose:** compare monthly sales, cost, gross profit and margin to understand seasonality, trend changes and unusual months.

**How to use:** review months in date order, distinguish current and prior periods when available, examine the same month across years if the report provides comparison, use branch/customer/item filters as relevant. Verify the latest month is complete or clearly identified as partial. Do not interpret an incomplete month as a full-month decline.

**Status:** earlier work identified Monthly Stat as a correction item; final completion and exact visual layout have not been independently confirmed.

### Customer — customer performance and segmentation

**Purpose:** identify customers driving sales, profitability, margin erosion, and opportunities for focused review.

**What to review:** customer identity, active/total customer counts, sales, GP, weighted margin, customer group/CPT, branch, exclusion status where present. Customer master records persist even if they have no sales in a selected period.

**How to use:** apply date, branch, customer/CPT and exclusion filters; sort by sales or GP; compare high-revenue low-margin customers with smaller high-margin accounts; review underlying transactions before suggesting a change. If filters fail to propagate, confirm relationship configuration with the administrator rather than interpreting totals.

### Item — product performance

**Purpose:** identify high- and low-profit products, cost/price anomalies, and groups with pricing opportunities.

**What to review:** item number and description, sales, quantity, cost, GP, margin, PPT, vendor and other item attributes where shown.

**How to use:** select an item, vendor or PPT, compare contribution rather than margin percentage alone. Look for items with negative GP, high sales and low margin, or unusually variable margins. Use Margin Exceptions for transaction evidence. Investigate unit-of-measure normalization and cost data if values appear implausible.

### Customer margin range — rolling 12 months (working page name)

**Purpose:** identify variation in realized margins by customer and item combination. Depending on the version, classification-aware and basic views may be separate pages or alternate layouts.

**Key values:** high, weighted average, low and spread for the latest 12 months; where pricing information exists, identify applicable pricing classification.

**How to use:** select customer, CPT, product and other relevant filters; sort by spread to find inconsistent pricing, then prioritize by sales and negative GP. Check extreme low/high observations in transaction details. A wide spread can result from valid negative margins, small sales denominators, returns or cost anomalies. It is not by itself proof of a bad matrix.

### Item margin range — rolling 12 months (working page name)

**Purpose:** compare profitability variation for an item across customers, customer groups and price rules.

**Key values:** high, weighted average, low, spread, sales/cost/GP, applicable L1–L4 or Unclass where available.

**How to use:** select item/PPT/vendor; inspect the customer-specific margins before revising an item-wide or group-wide price. Compare classification, costs, volume and applicable quantity/branch rules. The same item can have multiple classifications. When no pricing matrix is supplied, use the basic range analysis.

### Margin Exceptions — extreme margin review

**Purpose:** identify the transactions responsible for unusually high or low margins and quantify their business effect.

**Layout:** compact KPI area, exception summaries/charts and expandable transaction detail; current exact chart fields require report verification.

**How to use:**
1. Select period, branch, classification, customer or item as appropriate.
2. Investigate the extreme values in the detail table, including sales, cost, customer, item and GP.
3. Confirm the source invoice, cost definition, quantity and applicable exclusions.
4. Separate valid loss-making sales from source errors.
5. Treat exception review as an investigation, not automatic removal or automatic repricing.

Example: if sales are $100 and cost is $125, GP is −$25 and margin is −25%. When sales are very small compared with cost, spread may be exceptionally large; look at the underlying dollar amounts and denominator.

### Pricing Impact Simulator — preliminary opportunity analysis

**Purpose:** estimate potential incremental gross profit from a selected margin improvement, before evaluating price sensitivity more thoroughly.

**Controls:** pricing classification L1–L4 (initial focus L4), margin increase in percentage points, manual sales volume change and unit cost change where available. Filter by business segment and items/customers as desired.

**How to use:** select the classification and relevant scope; compare margin scenarios (e.g., +3, +5, +7 points) against current GP. Change cost/volume assumptions to explore alternatives. A manual volume change means a modeled increase or decrease in units relative to the historical baseline; it is not a historical trend or confirmed customer loss.

**Important:** this page is exploratory; it is not an export source. Use Price Sensitivity Analysis for existing classified pricing proposals. The two pages are alternatives; never add their profit opportunities together.

### Price Sensitivity Analysis — evaluate risk of price changes

**Purpose:** consider demand response to proposed pricing, estimate projected GP and determine the modeled break-even volume loss.

**Controls:** classification L1–L4 (default L4 originally proposed), margin increase, elasticity and unit cost change; branch/region/customer/CPT/item/PPT/vendor filters where implemented. The elasticity value is adjustable, not measured from the customer's actual behavior.

**How to use:**
1. Select classification and scope.
2. Choose target margin increase in percentage points and cost assumptions.
3. Adjust elasticity: zero means no modeled quantity response; −0.50 means a 1% selling-price increase is approximated as a 0.5% quantity decrease.
4. Compare projected price increase, quantity response, incremental GP and break-even volume loss.
5. Review CPT/PPT and customer/item detail. High sensitivity means a proposed change may be less attractive.
6. Move to Proposed Pricing Matrix & Export when the scenario is ready; changing the source slicers should update the live preview, not a saved historical scenario.

**Illustrative calculation:** current price $100, cost $75, gross margin 25%, volume 1,000 units. Target 30% is a five-percentage-point increase, not a five-percent price increase. Revised price = $75 ÷ (1 − 0.30) = $107.14. At elasticity −0.50 using the linear approximation, volume falls 3.57% to about 964 units. Projected GP is about $31,000 versus $25,000; modeled incremental GP about $6,000. Break-even volume loss is about 22.2%, assuming unchanged cost and a uniform loss rate. These are examples, not measured client results. Invalid margins/costs, quantities or zero denominators must be flagged; aggregate results should be calculated at the appropriate pricing grain before aggregation.

### Unclassified Pricing Opportunity — fallback pricing review

**Purpose:** identify unclassified transactions and model a target gross margin for new pricing recommendations.

**Controls:** target margin (initial proposed default 50%), preserve higher margins (default true originally), volume change, unit cost change, business filters.

**How to use:** select relevant scope, review current sales/GP/margin, choose target and determine whether to preserve margins already above target. Review potential new pricing rules and verify no existing applicable rule would be overridden. A 50% gross margin implies a price of twice cost for a simple cost-based price, not a 50% markup. Pricing basis/operator rules may require conversion.

**Prototype limitation:** the historical test dataset reportedly contained no qualifying Unclass transactions; blank or zero qualifying results may be expected. Visual field errors are a separate problem, not explained by absence of data. Ask the administrator to investigate errors; do not alter source classification merely to populate the chart.

### Proposed Pricing Matrix & Export — controlled implementation review

**Purpose:** consolidate recommendations from Price Sensitivity Analysis (existing L1–L4) and Unclassified Pricing Opportunity (new rules). Exclude Pricing Impact Simulator as an export source.

**Live Preview:** reflects selected source assumptions. Use independent include/exclude selections for classified and unclassified recommendations where implemented. Review current versus proposed pricing values, target margin, projected GP, status and effective date.

**Saved Scenario:** captures selected parameters and proposed rule records in SQL. Unlike Live Preview, saved records should not change when subsequent slicers or source data change. For a new target (e.g. 3 instead of 5 points), generate a new scenario/version rather than overwrite a previous approved scenario.

**Review and export steps:**
1. Confirm source page, client, filters, margin target, elasticity/cost/volume assumptions and effective date.
2. Save a new scenario explicitly. Current prototype uses a one-time local save operation; a commercial self-service button/workflow does not yet exist.
3. Refresh the appropriate report queries and select the saved scenario; verify totals match the source scenario and saved ID.
4. Compare rule-level current/proposed basis/operator/value, customer/group, item/group, branch, quantity and date applicability. Resolve overlaps, unsupported conversions and missing bases.
5. Approve only eligible proposals through the authorized workflow. Do not approve actual client pricing in the prototype merely to generate a demonstration.
6. Produce a review workbook and approved-only ERP CSV when supported. The test CSV contained synthetic records; Eclipse import format remains unverified. Do not upload a draft to a production ERP.
7. Retain audit history and approved version; implementation remains under client authority.

**Why saves matter:** client A may choose a three-point adjustment; client B may choose five. Each must retain their own parameters, proposals and approvals. The report must not silently reuse a hardcoded adjustment or another client's scenario.

### Blank — report template (administrator only)

**Purpose:** reusable layout for additional report pages: dynamic consulting-firm logo, firm name, client name, reporting date and Powered by VALCRYBI branding. ShowFirmLogo is intended to default true (as configured). The page is not a business-analysis view and should not be exposed as an operational user task. Maintain the template rather than manually hardcode one firm's branding into pages.

## 3. Suggested end-user workflows

| Business question | Recommended page sequence |
|---|---|
| How profitable is my business? | Overview → Overall Margin → Monthly Stat |
| Which customers drive losses? | Customer → Customer margin range → Margin Exceptions |
| Which products have inconsistent pricing? | Item → Item margin range → Margin Exceptions |
| How much profit could a price increase generate? | Pricing Impact Simulator → Price Sensitivity Analysis |
| How sensitive is the result to losing sales? | Price Sensitivity Analysis → adjust elasticity and compare break-even |
| How should unclassified transactions be priced? | Unclassified Pricing Opportunity → review with pricing manager |
| How do we implement an approved pricing change? | Price Sensitivity Analysis / Unclassified → Proposed Pricing Matrix & Export → saved scenario → approval → validated ERP import |

## 4. Troubleshooting

| Symptom | What to check |
|---|---|
| Wrong firm/client displayed | Verify report/client assignment; contact administrator if incorrect |
| Unexpected sales, margin or counts | Check period, filter context, cost definition, exclusions and data refresh |
| Filters do not change a visual | Check whether the page intentionally disables the interaction; administrator should verify relationships and slicer sync |
| No Unclass results | Check whether qualifying unclassified transactions actually exist; do not fabricate data |
| Visual error / missing field | Record page, visual and error details; administrator must repair field or measure |
| Price preview does not update | Verify selected source, active slicers and live-preview mode |
| Saved scenario does not update with slicer | Expected by design; create a new scenario instead |
| Export is empty | Check eligible approved records, not merely number of proposals; unresolved or unapproved records must not export |
| ERP import rejects file | Stop; compare verified ERP specification and test mappings before any production import |

Never send client transaction or credential data through unsecured support channels. Use authorized, redacted screenshots for troubleshooting.

## 5. Glossary and release checklist

- **CPT/PPT:** customer/product pricing groups.
- **ERP:** enterprise resource planning system supplying source transactional and pricing records.
- **Weighted margin:** total GP divided by total sales. Do not average percentages across unequal sales volumes.
- **Percentage point:** direct difference between rates, e.g. 25% to 30% = +5 points.
- **Scenario:** hypothetical assumptions and projected outcomes, not actual pricing or realized results.
- **Approval:** explicit authorized decision to include an eligible proposal; export does not prove ERP implementation.

Before publishing a final guide:
- Export exact visible and hidden page inventory from the current Power BI report; align names/order and reconcile any missing pages.
- Verify measures, slicer ranges/defaults, tooltips, interactions and Monthly Stat fix against the current report.
- Insert authorized, redacted screenshots for each actual page and use callouts to explain controls, charts and details.
- Confirm portal and commercial save/approve/export workflow when developed.
- Confirm tested ERP file schema, supported data feeds, user permissions, licensing and help/support process.
- Version the guide alongside each report release.

This is a working client-training and investor-diligence document. It is not yet certified as a complete manual for the latest commercial release.
