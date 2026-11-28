#!/usr/bin/env python3
"""Build docs/images/agent-workflow.png — the "how the agent works" diagram for README.md.

Deterministic ImageMagick drawing (no AI image generation) so every label is exact
and the asset can be regenerated after any change to skills/ or knowledge-base/.

Usage:  python3 scripts/build-agent-diagram.py
Needs:  ImageMagick 6 (`convert`) with the DejaVu font family installed.
"""
import os
import subprocess
import sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "docs", "images", "agent-workflow.png")

W, H = 1700, 1180
BOLD, REG, MONO = "DejaVu-Sans-Bold", "DejaVu-Sans", "DejaVu-Sans-Mono-Bold"

BG        = "#F4F7FB"
NAVY      = "#0B2545"
ACCENT    = "#1D6FE0"
MUTED     = "#5A6B80"
BORDER    = "#D8E2EF"
WHITE     = "#FFFFFF"
SKILL_BG  = "#EEF4FF"; SKILL_BD = "#BBD2F4"
KB_BG     = "#E9F6F1"; KB_BD    = "#A9DCC6"; KB_TX = "#14663A"
GR_BG     = "#FFF6E6"; GR_BD    = "#EDC67F"; GR_TX = "#8A5A00"
OUT_BG    = "#EAF6EF"; OUT_BD   = "#A9D9BC"; OUT_TX = "#14663A"
ARROW     = "#7E90A8"

args = ["convert", "-size", f"{W}x{H}", f"xc:{BG}"]


def draw(spec):
    args.extend(["-draw", spec])


def rrect(x1, y1, x2, y2, fill, stroke, r=14, w=2):
    draw(f"stroke '{stroke}' stroke-width {w} fill '{fill}' "
         f"roundrectangle {x1},{y1},{x2},{y2},{r},{r}")


def text(x, y, s, font=REG, size=15, fill=NAVY):
    args.extend(["-font", font, "-pointsize", str(size), "-fill", fill,
                 "-gravity", "NorthWest", "-annotate", f"+{x}+{y}", s])


def line(x1, y1, x2, y2, colour=ARROW, w=3, dash=None):
    d = f"stroke-dasharray {dash} " if dash else ""
    draw(f"{d}stroke '{colour}' stroke-width {w} fill none line {x1},{y1} {x2},{y2}")


def arrowhead(x, y, colour=ARROW, dx=0, dy=1, s=9):
    """Triangle pointing along (dx, dy), tip at (x, y)."""
    if dy:
        pts = f"{x},{y} {x-s},{y-s*1.6*dy} {x+s},{y-s*1.6*dy}"
    else:
        pts = f"{x},{y} {x-s*1.6*dx},{y-s} {x-s*1.6*dx},{y+s}"
    draw(f"stroke none fill '{colour}' polygon {pts}")


def elbow_down(x1, y1, x2, y2, midy, colour=ARROW):
    """Down from a panel, across, then down into a box top with an arrowhead."""
    line(x1, y1, x1, midy, colour)
    line(x1, midy, x2, midy, colour)
    line(x2, midy, x2, y2 - 10, colour)
    arrowhead(x2, y2, colour, dy=1)


# ── header ────────────────────────────────────────────────────────────────
text(60, 40, "How the Infeara Agent Works", BOLD, 40, NAVY)
text(62, 96, "Infeara Technologies  ·  www.infeara.com  —  24 Claude Agent Skills, "
             "one knowledge base, one delivery path", REG, 18, MUTED)
line(60, 132, 1640, 132, BORDER, 2)

# ── band 1: the two input libraries (y 164 – 524) ─────────────────────────
PY0, PY1 = 164, 524
PA = (60, PY0, 830, PY1)
PB = (870, PY0, 1640, PY1)
rrect(*PA, SKILL_BG, SKILL_BD)
rrect(*PB, KB_BG, KB_BD)

text(PA[0] + 24, PA[1] + 22, "SKILLS LIBRARY", BOLD, 15, ACCENT)
text(PA[0] + 24, PA[1] + 48, "24 persona skills — skills/<name>/SKILL.md", BOLD, 19, NAVY)
groups = [
    ("Executive", "CEO · CFO · CTO · COO · Founder · Co-founder"),
    ("Go-to-market", "CMO · Marketing · Sales · Digital · SEO/AEO · Content"),
    ("Technology", "R&D · Cloud · DevOps · Server · Network · Cyber Security"),
    ("Assurance", "Lead Auditor · CISO Auditor · Compliance · Legal"),
    ("Operations", "Client Success · Business & Management"),
]
for i, (g, names) in enumerate(groups):
    y = PA[1] + 100 + i * 46
    rrect(PA[0] + 24, y, PA[0] + 178, y + 36, WHITE, SKILL_BD, r=9, w=1.5)
    text(PA[0] + 38, y + 9, g, BOLD, 14.5, NAVY)
    text(PA[0] + 196, y + 9, names, REG, 14.5, MUTED)

text(PB[0] + 24, PB[1] + 22, "KNOWLEDGE BASE", BOLD, 15, KB_TX)
text(PB[0] + 24, PB[1] + 48, "Company ground truth — knowledge-base/", BOLD, 19, NAVY)
kb = [
    ("company-profile.md", "verified facts from www.infeara.com"),
    ("brand/", "letterhead · logo · CEO signature image"),
    ("templates/", "proposal · report · letter shells"),
    ("documents/", "policies · certificates · brochures"),
    ("references/", "SLA schedules · rate cards · glossary"),
]
for i, (f, d) in enumerate(kb):
    y = PB[1] + 100 + i * 46
    rrect(PB[0] + 24, y, PB[0] + 250, y + 36, WHITE, KB_BD, r=9, w=1.5)
    text(PB[0] + 38, y + 10, f, MONO, 13.5, NAVY)
    text(PB[0] + 268, y + 9, d, REG, 14.5, MUTED)

# ── band 2: the five-step pipeline (y 580 – 770) ──────────────────────────
SY0, SY1 = 580, 770
BW, GAP = 280, 45
steps = [
    ("REQUEST", ["User asks in plain language", '"Review our pricing model"', '"Draft a client proposal"']),
    ("MATCH & ROUTE", ["Skill description matched,", "plus CLAUDE.md routing table", "auto · explicit · chained"]),
    ("LOAD PERSONA", ["Role · Company Context", "Operating Principles", "Playbooks & Frameworks"]),
    ("GROUND IN FACTS", ["Exact service names,", "claims policy and SLA model,", "letterhead + signature"]),
    ("DELIVER", ["Document, plan or decision", "Quality Checklist passed,", "Guardrails respected"]),
]
xs = [60 + i * (BW + GAP) for i in range(5)]
for i, (title, lines) in enumerate(steps):
    x = xs[i]
    rrect(x, SY0, x + BW, SY1, WHITE, BORDER, r=16, w=2)
    draw(f"stroke none fill '{ACCENT}' circle {x+36},{SY0+36} {x+36},{SY0+19}")
    text(x + 30, SY0 + 25, str(i + 1), BOLD, 17, WHITE)
    text(x + 62, SY0 + 24, title, BOLD, 16.5, NAVY)
    line(x + 22, SY0 + 66, x + BW - 22, SY0 + 66, BORDER, 1.5)
    for j, ln in enumerate(lines):
        text(x + 22, SY0 + 84 + j * 30, ln, REG, 14.5, MUTED)
    if i < 4:
        ax = x + BW
        mid = (SY0 + SY1) // 2
        line(ax + 4, mid, ax + GAP - 12, mid, ACCENT, 3.5)
        arrowhead(ax + GAP - 4, mid, ACCENT, dx=1, dy=0)

# connectors: the two libraries feed steps 3 and 4
MID = 552
elbow_down((PA[0] + PA[2]) // 2, PA[3], xs[2] + BW // 2, SY0, MID, ACCENT)
elbow_down((PB[0] + PB[2]) // 2, PB[3], xs[3] + BW // 2, SY0, MID, KB_TX)
text(500, 530, "loads the right persona", BOLD, 14, ACCENT)
text(1006, 530, "supplies company facts", BOLD, 14, KB_TX)

# ── band 3: guardrails (left) + deliverables (right)  (y 850 – 1100) ──────
GY0, GY1 = 850, 1100
rrect(60, GY0, 900, GY1, GR_BG, GR_BD)
text(84, GY0 + 22, "GUARDRAILS — ALWAYS ON", BOLD, 15, GR_TX)
gr = [
    "Never invent financials, client facts, evidence or legal advice",
    "No borrowed logos, testimonials or unearned certifications",
    "Unverified facts are marked [TO CONFIRM], never guessed",
    "CEO signature only on a document that is genuinely approved",
    "Spans domains? Chain skills — CEO → CFO → Legal, not a takeover",
]
for i, g in enumerate(gr):
    y = GY0 + 62 + i * 40
    draw(f"stroke none fill '{GR_BD}' circle {96},{y+8} {96},{y+3}")
    text(116, y, g, REG, 15, "#6B4A12")

line(480, GY0, 480, SY1 + 16, GR_BD, 3, dash="7 6")
arrowhead(480, SY1 + 8, GR_BD, dy=-1)
text(496, 806, "constrains every step", BOLD, 13.5, GR_TX)

rrect(940, GY0, 1640, GY1, OUT_BG, OUT_BD)
text(964, GY0 + 22, "WHAT YOU GET", BOLD, 15, OUT_TX)
outs = [
    "Proposal or quotation on Infeara letterhead",
    "Monthly service report · risk register · ADR",
    "Decision memo, board update or audit response",
    "Published service names, sourced figures",
    "A named owner, a next step and a review date",
]
for i, o in enumerate(outs):
    y = GY0 + 62 + i * 40
    rrect(964, y - 4, 988, y + 20, WHITE, OUT_BD, r=5, w=1.5)
    text(969, y - 1, "✓", BOLD, 15, OUT_TX)
    text(1004, y, o, REG, 15, "#1B4D33")

line(xs[4] + BW // 2, SY1, xs[4] + BW // 2, GY0 - 12, ACCENT, 3.5)
arrowhead(xs[4] + BW // 2, GY0, ACCENT, dy=1)

# ── footer ────────────────────────────────────────────────────────────────
line(60, 1128, 1640, 1128, BORDER, 2)
text(60, 1142, "Edit skills/ then re-mirror to .claude/skills/  ·  "
               "diagram source: scripts/build-agent-diagram.py", REG, 13.5, MUTED)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
args.extend(["-depth", "8", OUT])
r = subprocess.run(args, capture_output=True, text=True)
if r.returncode != 0:
    print(r.stderr, file=sys.stderr)
    sys.exit(1)
print(f"wrote {OUT}")
