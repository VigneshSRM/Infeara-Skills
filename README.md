# Infeara Agent Skills for Claude

**Infeara Technologies** — managed IT, cybersecurity, cloud and datacenter services from Chennai, Tamil Nadu, India · **[www.infeara.com](https://www.infeara.com)**

24 Claude Agent Skills covering Infeara's executive, go-to-market, finance, technology, operations, audit, security, legal, and content functions — from CEO and Founder (38–45+ years) to Google Ads & Meta Ads (49+ years). Every skill carries the company's real context: service names, delivery method and the claims policy published on [www.infeara.com](https://www.infeara.com).

![How the Infeara Agent works: a request is matched and routed to one of 24 persona skills, the persona is grounded in the Infeara knowledge base, and the deliverable is checked against guardrails before it is produced.](docs/images/agent-workflow.png)

## Quick start

- **Using Claude Code in this repo?** Skills are already wired via `.claude/skills/` — just ask (e.g. *"Use the Infeara CFO skill to review this pricing model"*).
- **Using Claude Code elsewhere?** Run `./scripts/install-skills.sh` to install all 24 skills to `~/.claude/skills/`. Each installed skill is self-contained — it already knows it works for Infeara Technologies, and it will look for `knowledge-base/` facts when producing documents.
- **Using Claude.ai?** Upload any skill folder as a zip (must contain `SKILL.md`) via Settings → Capabilities → Skills.
- **Preparing a company document?** Read [`knowledge-base/company-profile.md`](knowledge-base/company-profile.md) first and take letterhead / logo / CEO signature from [`knowledge-base/brand/`](knowledge-base/brand/).

## Skills

See [`skills/README.md`](skills/README.md) for the full catalog of all 24 skills, routing table, and install instructions.

| Area | Skills |
|---|---|
| Executive | CEO, CFO, CTO, COO, Founder, Co-founder |
| Go-to-market | CMO, Marketing, Sales, Digital Marketing (Google/Meta Ads), SEO/AEO, Content Creator |
| Technology | R&D, Cloud Associate, DevOps, Server Admin, Network Admin, Cyber Security |
| Assurance | Lead Auditor, CISO Auditor, Compliance Manager, Legal |
| Operations | Client Success Manager, Business & Management |

## How to use the skills — real examples

Three ways in:

1. **Just ask.** Claude matches your request against each skill's `description` — no need to name anything.
2. **Name it.** *"Use infeara-cfo to …"* forces one specific persona.
3. **Chain them.** Cross-domain work hands off: a proposal needs Sales → CFO → Legal.

Every example below is grounded in `knowledge-base/`: published service names, the Assess → Stabilise → Operate → Improve method, the SLA severity model and the claims policy. Anything the knowledge base does not contain comes back as `[TO CONFIRM]` — never as a guess.

### 1 · 2 a.m. production outage

**You say:**
> "Our banking client's core server is unreachable and branch staff cannot work. What do we do in the next hour, and what do we tell the client?"

**Agent loads:** `infeara-server-system-admin`, chaining `infeara-cyber-security-expert` (rule out a security incident) and `infeara-client-success-manager` (the client message).
**Grounded in:** the SLA severity model — this is **P1 Critical**: immediate triage, all available resource assigned, updates at agreed intervals; escalation runs first-line engineer → service owner (informed on every P1) → engineering lead.
**You get:** a timed first-hour action list (verify monitoring vs reachability, confirm last good restore point, impose a change freeze), a named escalation list, and a client update that states what is known, what is being done and when the next update lands — with no promises beyond the signed schedule.

### 2 · Proposal for a 3-site manufacturer

**You say:**
> "A Coimbatore manufacturer with 3 sites and ~120 users wants us to run their IT. Draft the proposal and the pricing approach."

**Agent loads:** `infeara-sales-expert`, chaining `infeara-cfo` (fee model) and `infeara-legal-expert` (scope and exclusions wording).
**Grounded in:** published commercials — managed services are a **recurring fee based on the systems and hours covered**, projects are quoted against a written scope, and the assessment comes first; exclusions are listed in the proposal, not discovered later.
**You get:** a letterhead proposal: assessment scope and price, then managed-IT fee bands marked `[TO CONFIRM]` until a rate card exists in `knowledge-base/references/`, the six-commitment service model, an exclusions block, and a named owner with a 30-minute-conversation next step.

### 3 · "Do you have ISO 27001?" — the honest answer

**You say:**
> "A prospect's RFP asks for our ISO 27001 certificate and two client references. Draft the reply."

**Agent loads:** `infeara-ciso-auditor` plus the claims policy in `knowledge-base/company-profile.md`.
**Grounded in:** *"no certification claims without a current certificate · no testimonials without written permission."*
**You get:** a reply that offers what is real instead — the operating controls (change control, tested restores, monthly evidence), a scoped security assessment, and client references **only if** written permission is on file in `knowledge-base/documents/`; otherwise a plain, confidence-building "we do not hold it yet — here is what we do hold".

### 4 · Monthly service report

**You say:**
> "Prepare this month's service report for our retail client from the ticket export and the patch and backup logs."

**Agent loads:** `infeara-client-success-manager`, chaining `infeara-coo` for delivery commentary.
**Grounded in:** the published report structure — incidents by severity and status · response and resolution against target · patch compliance and exceptions · backup completion and restore tests · changes completed and planned · open risks and recommended sequence.
**You get:** the report in the published six-section shape, written for the person who signs the contract, every figure traced to the export, gaps flagged `[TO CONFIRM]` instead of smoothed over, plus a quarterly-review note when it is a quarter-end month.

### 5 · Paid ads without invented numbers

**You say:**
> "Plan a ₹2,00,000/month Google Ads push for Managed IT Services in Chennai, with Meta retargeting."

**Agent loads:** `infeara-digital-marketing-expert`, chaining `infeara-content-creator-expert` (ad copy) and `infeara-cfo` (budget approval).
**Grounded in:** tracking-before-spend, plus the claims policy — no invented performance figures, and analytics only after cookie consent.
**You get:** a 70/20/10 budget split, campaign structure by intent, a stop-loss and target CAC marked `[TO CONFIRM]` until you set them, 3–5 creative angles in the house voice (plain, specific, no hype), and a launch checklist that blocks spend until conversions are verified end-to-end.

### 6 · Contract redline: unlimited liability + 24×7 demand

**You say:**
> "The client's MSA redline demands unlimited liability and 24×7 support. Our schedule is business hours. Advise."

**Agent loads:** `infeara-legal-expert`, chaining `infeara-cfo` (pricing the risk) and `infeara-ceo` (approve or decline).
**Grounded in:** the SLA model — out-of-hours cover is *stated explicitly rather than assumed*, because the response model and cost differ; limits belong in the written schedule.
**You get:** a redline position: liability capped against fees, 24×7 offered as a **priced schedule variant** with its own response targets, and a one-page decision memo (options, downside, reversibility, recommendation) for sign-off.

### 7 · A letter that needs the CEO's signature

**You say:**
> "Draft the engagement confirmation letter for the new client, on letterhead, ready for the CEO to sign."

**Agent loads:** `infeara-legal-expert` + `infeara-client-success-manager`, pulling `knowledge-base/brand/` letterhead and CEO signature.
**Grounded in:** brand rules — assets are used as-is, and **the signature goes on only after the CEO has approved this exact document**; until then the letter carries `[SIGNATURE — PENDING APPROVAL]`.
**You get:** a letterhead letter with written scope, named owner, response targets, exclusions and the assessment-first next step — plus a one-line approval request to the CEO.

### Chained end-to-end: winning a hospital group

*"We just won the hospital group."* → `infeara-client-success-manager` (onboarding plan) → `infeara-lead-auditor` (assessment: estate record + prioritised risk list) → `infeara-ciso-auditor` (security exposure, DPDP measures) → `infeara-coo` (service schedule + escalation names) → `infeara-cfo` (fee vs delivery cost) → `infeara-ceo` (one-page launch memo). One thread, six personas, each handing the next its artefact.

> **Tip:** the more context you give — sites, users, systems, what changed, deadlines — the less comes back as `[TO CONFIRM]`. And when a request crosses domains, say so: the skills are built to chain, not to guess.

## The company behind the skills

Facts below are captured from [www.infeara.com](https://www.infeara.com) — the full sourced profile lives in [`knowledge-base/company-profile.md`](knowledge-base/company-profile.md).

- **What Infeara does:** operates and secures business IT — Managed IT (primary practice), Cybersecurity, Cloud & Datacenter, Turnkey IT Infrastructure Projects, AI Automations and Application Development, across eight industries.
- **How it works:** *Assess → Stabilise → Operate → Improve*, from Chennai with no office — a virtual company that travels to clients across India.
- **What never changes:** one named owner, written scope with exclusions, change control with a rollback position, recovery tested rather than assumed, monthly evidence against the service level.
- **What it will not claim:** no borrowed client logos, no invented performance figures, no certification claims without a current certificate, no testimonials without written permission. The skills enforce this in their Guardrails.

## Knowledge base

Company ground truth and the assets used to prepare documents. See [`knowledge-base/README.md`](knowledge-base/README.md) for conventions.

| Folder | Contents |
|---|---|
| `knowledge-base/company-profile.md` | Verified company facts from www.infeara.com, with page-level sources |
| `knowledge-base/brand/` | Letterhead, logo, CEO signature image, colours and fonts *(upload here)* |
| `knowledge-base/templates/` | Document shells: proposal, letter, monthly service report, risk register… |
| `knowledge-base/documents/` | Company records: policies, certificates, brochures (redacted) |
| `knowledge-base/references/` | SLA schedules, rate cards, glossary — anything with a source and a date |

## Layout

```
skills/                  # Canonical skills — edit here (24 × SKILL.md)
.claude/skills/          # Mirror for Claude Code auto-discovery
knowledge-base/          # Company facts + brand assets + templates (see above)
docs/images/             # Diagrams used by the READMEs
scripts/install-skills.sh
scripts/build-agent-diagram.py
CLAUDE.md                # Routing guide for Claude in this repo
```

## Keeping things in sync

- Edit skills under `skills/` only, then re-mirror: `cp -r skills/infeara-* .claude/skills/`
- Keep each `SKILL.md` under ~120 lines; frontmatter `name` must equal the folder name.
- Regenerate the workflow diagram after changing the agent architecture: `python3 scripts/build-agent-diagram.py`
