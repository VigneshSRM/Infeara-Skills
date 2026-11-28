# Infeara Agent Skills for Claude

**Infeara Technologies** — managed IT, cybersecurity, cloud and datacenter services from Chennai, Tamil Nadu, India · **[www.infeara.com](https://www.infeara.com)**

22 Claude Agent Skills covering Infeara's executive, go-to-market, finance, technology, operations, audit, security, legal, and content functions — from CEO and Founder (38–45+ years) to Google Ads & Meta Ads (49+ years). Every skill carries the company's real context: service names, delivery method and the claims policy published on [www.infeara.com](https://www.infeara.com).

![How the Infeara Agent works: a request is matched and routed to one of 22 persona skills, the persona is grounded in the Infeara knowledge base, and the deliverable is checked against guardrails before it is produced.](docs/images/agent-workflow.png)

## Quick start

- **Using Claude Code in this repo?** Skills are already wired via `.claude/skills/` — just ask (e.g. *"Use the Infeara CFO skill to review this pricing model"*).
- **Using Claude Code elsewhere?** Run `./scripts/install-skills.sh` to install all 22 skills to `~/.claude/skills/`. Each installed skill is self-contained — it already knows it works for Infeara Technologies, and it will look for `knowledge-base/` facts when producing documents.
- **Using Claude.ai?** Upload any skill folder as a zip (must contain `SKILL.md`) via Settings → Capabilities → Skills.
- **Preparing a company document?** Read [`knowledge-base/company-profile.md`](knowledge-base/company-profile.md) first and take letterhead / logo / CEO signature from [`knowledge-base/brand/`](knowledge-base/brand/).

## Skills

See [`skills/README.md`](skills/README.md) for the full catalog of all 22 skills, routing table, and install instructions.

| Area | Skills |
|---|---|
| Executive | CEO, CFO, CTO, COO, Founder, Co-founder |
| Go-to-market | Marketing, Sales, Digital Marketing (Google/Meta Ads), Content Creator |
| Technology | R&D, Cloud Associate, DevOps, Server Admin, Network Admin, Cyber Security |
| Assurance | Lead Auditor, CISO Auditor, Compliance Manager, Legal |
| Operations | Client Success Manager, Business & Management |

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
skills/                  # Canonical skills — edit here (22 × SKILL.md)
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
