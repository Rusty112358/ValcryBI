# Client portal — proposed MVP requirements

**Status: development not started.** Year 1 milestone; current SQL and Power BI prototype does not constitute a live customer portal. Detailed architecture and cost estimates are pending.

## Proposed workflow and features

| Module | Intended functionality |
|---|---|
| Identity and access | Secure login, authorized client/firm roles, tenant isolation, account administration |
| Client onboarding | Client configuration, assigned consulting firm, ERP/version, data mapping and processing setup |
| Monthly data upload | Customer master, item master, invoices, price matrix; required-file checklist, validation and upload history |
| Processing status | Submission receipt, validation results, status and error messages, report availability |
| Sales IQ reports | Secure embedded or linked Power BI reports; dynamic firm and client branding |
| Pricing decisions | Capture selected scenarios, persist immutable versions, review and approve eligible proposals, download validated ERP import and review files |
| Review and support | Optional client master/exclusion review, support requests and notifications; publication not contingent on optional participation |
| Administration | Client and consulting-firm assignment, authorized role management, audit logs and access revocation |

These are proposed functional requirements, not built features. Confirm UX, role permissions, authentication, hosting, report embedding, pricing approval process, licensing and security architecture before coding.

## Delivery sequence

1. Design information architecture and access model; prototype portal navigation with synthetic data.
2. Build authentication, tenant authorization and secure intake.
3. Connect SQL processing and report delivery; verify mapping, rejection and retry.
4. Implement explicit scenario saving, authorized approval and download; validate ERP format.
5. Test isolation, security, backup/restore and client self-service with authorized pilot participants before commercial launch.

The existing one-time local Power BI save command remains a prototype workflow until replaced by a supported client portal operation.

## Acceptance gates

No client can access another tenant's data or reports; upload validation and error recovery work; audit events are attributable; published financials reconcile with source; export cannot include unauthorized, unresolved or unapproved rules. No claim of deployment or certification before tests. Year 1 budget must include portal development and ongoing cloud/software/support cost validation.
