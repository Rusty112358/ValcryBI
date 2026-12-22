# Technology roadmap and control architecture

**VALCRYBI | Sales IQ | Working draft v0.1 | December 21, 2026**

Confidential planning draft. Not an offer of securities; forecasts, planned capabilities and proposed terms are not verified commercial results.

## Current prototype and target
Current: **SQL Server backend approximately 90% developed (founder estimate, not a production-readiness assessment).** Existing SQL Server development database, standardized masters and transaction data, Power BI analytics and scenario tabs with saved SQL records. Prototype has dynamic consulting firm/client branding. No live cloud deployment or certification asserted. **Client portal: not started.** Portal implementation, including client self-service, is a major Year 1 development deliverable. See [Client Portal Requirements](Client%20Portal%20Requirements.md).
Target: managed U.S. cloud portal and tenant-scoped service, standardized ingest and metrics, secured reporting, approval and export; Microsoft-centric infrastructure subject to capacity and license review.

## Target processing architecture
```mermaid
flowchart LR
  A[Client monthly file upload] --> B[Encrypted intake and file audit]
  B --> C[ERP mapping and validation]
  C --> D[Tenant-scoped SQL data and master history]
  D --> E[Margin and pricing analytics]
  E --> F[Power BI reports and scenario preview]
  F --> G[Versioned proposed pricing rules]
  G --> H[Client review and approval]
  H --> I[Validated ERP file export]
  D --> J[Authorized AI analysis]
```

Required files: customer master, item master, invoices, pricing matrix; cost and pricing basis coverage tested during onboarding. Preserve 36 months where permitted, immutable import history, client-specific ERP version/mapping, permanent master IDs and review history. Validate duplicates per client policy, exclusions, kit logic, returns, branch and date alignment. Keep source prices unchanged. Use weighted margin (GP/sales). Do not average transaction margins to aggregate. Retain effective dates, precedence, operator/basis, quantities and rule keys; block unmappable or overlapping proposals.

## Control and security roadmap
- Tenant identifiers, authorized tenant resolution, least privilege, row-level and export authorization; test isolation on reports, AI responses, imports and admin actions.
- U.S. hosting region decision, encrypted data in transit/at rest, MFA and identity provider, no passwords in scripts, backup/restore tests and monitoring.
- Define retention/deletion, privacy notices, confidential client data agreements, incident response and business continuity. Establish access audit and approval event history.
- No claims of SOC 2, ISO or legal compliance certification. Validate through appropriate security review before launch.
- Review report snapshot freshness and the monthly processing/rollback workflow. Client participation optional for data review and cannot block publication unless safety/quality threshold requires a hold.

## Pricing research and AI
Preview uses historical data and selected target margin/cost/volume; elasticity is user-selected, not a measured predictive model. Future R&D may estimate uncertainty, heterogeneity, confounding, cold starts and data quality; evaluate with time holdouts and counterfactual limitations. Protect client information, prevent cross-tenant retrieval, cite source measures, require human approval for pricing or marketing actions and log AI use. No inference of sharing client data across tenants for pricing; independent client-specific decisions and legal review.

## Milestone gates
Phase 1 (months 1–3): install staged work with rollback, verify SQL/matrix, data rights, import format and report fixes. Phase 2 (4–6): build the client portal and cloud architecture, identity/tenant tests, secure portal intake, backup restore and licensing estimate. Phase 3 (7–9): investor-introduced pilot data, repeatable mapping/export and performance tests. Phase 4 (10–12): security review, pilot acceptance, contracted launch criteria, cost benchmarks. Year 2 onwards: supported ERP integrations, scaling and research/add-ons.

## Operating costs
Initial Microsoft/Azure $100/month increments $100 per 10-client block; AI $400/month assumption. Actual Power BI embedding, Azure SQL, storage, API/agent consumption, tenant configuration, licensing (including G5 eligibility), dedicated capacity and monitoring require quotes/measurement. Infrastructure upgrade and software rental costs beyond allowance remain reserve items.
