# `templates/` — reusable document shells

Blank structures an agent fills in to produce Infeara documents. Templates keep output consistent and stop the agent inventing a format each time.

## Suggested templates to add

| Template | Filename | Used by skill |
|---|---|---|
| Business letter (on letterhead) | `letter-template.md` | all |
| Service proposal | `proposal-template.md` | `infeara-sales-expert`, `infeara-ceo` |
| Quotation / BOQ | `quotation-template.md` | `infeara-sales-expert`, `infeara-cfo` |
| MSA / SOW skeleton | `msa-sow-template.md` | `infeara-legal-expert` |
| Monthly service report | `monthly-service-report.md` | `infeara-client-success-manager`, `infeara-coo` |
| Assessment / estate record | `assessment-report-template.md` | `infeara-lead-auditor`, `infeara-ciso-auditor` |
| Risk register | `risk-register-template.md` | `infeara-ciso-auditor`, `infeara-compliance-manager` |
| Change request record | `change-record-template.md` | `infeara-devops-expert`, `infeara-server-system-admin` |
| Incident report | `incident-report-template.md` | `infeara-cyber-security-expert` |
| ADR | `adr-template.md` | `infeara-cto` |
| Blog / insight article | `insight-article-template.md` | `infeara-content-creator-expert` |

## Template conventions

- Markdown, with `{{PLACEHOLDER}}` tokens for everything that must be filled in.
- A `<!-- guidance: … -->` comment above each section saying what belongs there and what must never be invented.
- Include the standard Infeara blocks where relevant: **named owner**, **written scope**, **exclusions**, **response targets**, **rollback position**, **monthly evidence**.
- Every template should end with an approval block: prepared by, reviewed by, approved by, date, and `[SIGNATURE — PENDING APPROVAL]` unless a signed asset is confirmed in `../brand/`.

## Anchor blocks worth reusing

The published monthly service report contains exactly these sections (from https://www.infeara.com/sla):

```
Incidents by severity and status
Response and resolution against target
Patch compliance and exceptions
Backup completion and restore tests
Changes completed and planned
Open risks and recommended sequence
```

The published change-control record is: **Request → Approval → Window → Rollback → Record.**

The published engagement outputs are: estate record + prioritised risk list → stable base with evidence → operating service with a service level → rolling improvement plan with owners and dates.

## Index

| File | What it produces | Status |
|---|---|---|
| *(empty)* | | Awaiting upload |
