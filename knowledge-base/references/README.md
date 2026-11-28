# `references/` — facts used repeatedly in client work

Quick-lookup material an agent consults while drafting: service catalogues, SLA schedules, rate cards, industry notes, tool and vendor lists.

## Current state

The verified company facts captured from https://www.infeara.com already live in **`../company-profile.md`** — service catalogue, industries, delivery method, SLA severity model, escalation path, monthly report contents, exclusions, pricing approach and the claims policy. **Read that first.** Do not duplicate it here.

Put material in this folder when it is *more specific or more authoritative* than the public website:

| Reference | Filename | Source required |
|---|---|---|
| Signed SLA schedule (per client or standard) | `sla-schedule-standard.md` | Signed document — never inferred |
| Rate card / price bands | `rate-card.md` | Approved by CFO |
| Service-to-skill mapping | `service-skill-map.md` | Derived from `../company-profile.md` + `skills/` |
| Industry-specific notes | `industry-<name>.md` | Named source |
| Tooling and vendor standards | `tooling-standards.md` | Approved by CTO |
| Glossary of Infeara terms | `glossary.md` | Company usage |
| Competitor / market notes | `market-notes.md` | Named, dated source |

## Rules

1. **Every number needs a source and a date** — document name, page URL, or "confirmed by \<name\>, \<date\>". An unsourced figure is not a reference.
2. **Never infer SLA numbers.** The website deliberately does not publish acknowledge/resolve/update intervals; they exist only in signed service schedules. If a schedule is not in this folder, the agent must say so rather than propose a number as fact.
3. **Mark currency.** Each file starts with `Source:` and `Verified:` lines. Stale references get marked superseded, not deleted silently.
4. **No client confidential data.** Aggregate or redact; keep client-specific material out of the repo.

## Index

| File | What it covers | Source | Verified |
|---|---|---|---|
| *(empty)* | | | Awaiting upload |
