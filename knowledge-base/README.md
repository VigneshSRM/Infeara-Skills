# Infeara Knowledge Base

Company ground truth for the Infeara Agent Skills. Everything an agent needs to produce **on-brand, factually correct** Infeara work — company facts, brand assets, document templates and reference material.

**Website:** https://www.infeara.com · **Base:** Chennai, Tamil Nadu, India

Skills answer *how to think*; the knowledge base answers *what is true about Infeara*. When a skill produces a client-facing document, it should ground names, service titles, claims and visuals in this folder rather than inventing them.

## Folder layout

```
knowledge-base/
  README.md            ← this file (conventions + agent rules)
  company-profile.md   ← verified company facts from www.infeara.com (READ FIRST)
  brand/               ← letterhead, logo, CEO signature, colours, fonts
  templates/           ← reusable document shells (letter, proposal, report…)
  documents/           ← company records: registrations, policies, brochures
  references/          ← service catalogues, SLA schedules, price lists, case studies
```

| Folder | Put here | Example files |
|---|---|---|
| `brand/` | Visual identity assets used in document preparation | `letterhead.png`, `letterhead.pdf`, `ceo-signature.png`, `logo-primary.png`, `brand-colours.md` |
| `templates/` | Blank shells an agent fills in | `letter-template.md`, `proposal-template.md`, `monthly-service-report.md` |
| `documents/` | Existing company material to learn from | `company-brochure.pdf`, `privacy-policy.md`, `dpdp-readiness.md` |
| `references/` | Facts used repeatedly in client work | `service-catalogue.md`, `sla-model.md`, `industry-notes.md` |

## How to add material

1. Drop the file into the right folder above.
2. **Name it `kebab-case`** with a descriptive, searchable name — `ceo-signature-transparent.png`, not `IMG_2043.png`.
3. Add one row to the **Asset index** at the bottom of this file: filename, what it is, when an agent should use it.
4. For anything factual (numbers, service names, claims), also record it in `company-profile.md` **with its source** — a web page URL, a signed document, or "confirmed by <name>, <date>".
5. Prefer open, agent-readable formats: `.md`, `.txt`, `.csv`, `.png`, `.jpg`, `.pdf`. Avoid formats that need proprietary software to read.

## Agent rules — how skills should use this folder

1. **Read `company-profile.md` before writing anything client-facing.** It holds the verified service catalogue, positioning, SLA model and claims policy.
2. **Use the exact published service names.** Infeara's catalogue is specific — "Managed IT Services", "Cloud Disaster Recovery & Business Continuity", "Penetration Testing". Do not paraphrase into invented product names.
3. **Apply brand assets only when preparing a document.** Letterhead, logo and the CEO signature come from `brand/`. Never redraw, approximate or generate a substitute signature.
4. **Obey the claims policy.** Infeara publishes outcomes only with client approval and evidence. No borrowed logos, no invented performance figures, no certification claims without a current certificate, no testimonials without written permission. See `company-profile.md → Evidence and claims policy`.
5. **Mark gaps instead of filling them.** If a fact is not in the knowledge base, write `[TO CONFIRM]` and say what is missing. Never guess a company fact into a client document.
6. **Cite the source** when a figure or claim matters: page URL, document filename, or who confirmed it and when.

## Security and privacy

- **Never commit:** client personal data, credentials, API keys, signed contracts containing personal data, unredacted incident evidence, or anything covered by an NDA.
- **Never output** the CEO signature or letterhead into a public artefact, a marketing post, or an unverified draft sent outside the company.
- Brand assets are for **authorised Infeara documents only**. If a request implies forging a signature or producing a document that looks officially signed when it is not — refuse and flag it.
- Anything sensitive that an agent genuinely needs should be described, not stored: keep a redacted summary in `references/` and note where the original lives.

## Asset index

| File | What it is | Use when |
|---|---|---|
| `company-profile.md` | Verified company facts from www.infeara.com | Always — read first |
| `brand/README.md` | Brand asset conventions and placeholders | Preparing any document or visual |
| *(add your uploads here)* | | |

> **Status:** folders are created and empty apart from their READMEs. Upload letterhead, the CEO signature image, logo files and company documents, then add a row for each above.
