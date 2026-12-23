# Consulting PM Toolkit (Agent Skill)

[![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-Open%20Spec-blue)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An open-source, management-consulting-grade **Project Management Agent Skill** built on top-tier strategy consulting practices (Pyramid Principle, Backward Planning from Dummy Deliverables, In/Out-of-Scope Alignment, Executive RAG Reporting, Stakeholder & Risk Governance, and Structured Facilitation).

Designed with **Progressive Disclosure** so coding and productivity agents keep token usage low while loading battle-tested playbooks only when needed.

---

## What It Covers

| Lifecycle / Module | Deliverables & Capabilities |
|---|---|
| **01. Kickoff & Charter** | Kickoff agendas, Partnership-on-a-Page, Project Charters, In/Out-of-Scope tables, Dummy Deliverable back-planning, Workstreams, Governance & Team Norms |
| **02. Status & Governance** | 1-page RAG Dashboards (Time / Cost / Quality & Scope), OKR Updates, Budget Variance (Budget / AC / EAC), Parking Lot, Project Completion & Debrief Reports |
| **03. Stakeholders & Risks** | Stakeholder Register, Power × Impact Matrix, Social Styles, RACI Matrix, Communication Plan, 5×5 Likelihood × Impact Risk Matrix & Mitigation Plans |
| **04. Workshops & Meetings** | 12-Dimension Assumption Testing, Data-Driven Workshops, Co-Creation Workshops, SCQ & Pyramid Exercises, and 13 Ready-to-Use Meeting Agendas |
| **05. Executive & Board** | Steering Committee & Sounding Board updates, Executive Summaries, Quarterly Board Decks (Financial Cockpit, Roadmap, Working Sessions) |
| **06. Operational Trackers** | Standardized schemas for 11 tracking logs + 2 narrative templates, plus a zero-dependency Python CLI generator (`scripts/generate_trackers.py`) |
| **07. Storyline & QA** | Pyramid Principle, Action Titles, Storyline-by-Titles Test, One Message Per Unit, and Content/Formatting QA Checklists |

---

## Installation

Compatible with any runtime supporting the [Agent Skills open specification](https://agentskills.io/specification) (Claude Code, Codex, Gemini CLI, Antigravity, Cursor, Copilot CLI).

### Option A: Personal (Global) Install

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git

# Claude Code
cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/

# Cross-runtime alias (Codex / Gemini CLI / Copilot CLI / Antigravity)
mkdir -p ~/.agents/skills
cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/
```

### Option B: Project-Local Install

```bash
mkdir -p .agents/skills
cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/
```

---

## Repository Architecture

```text
consulting-pm-toolkit/
├── README.md
├── LICENSE
└── skills/
    └── consulting-pm-toolkit/
        ├── SKILL.md                             # Lightweight entry point & routing rules
        ├── scripts/
        │   └── generate_trackers.py             # CLI generator for CSV / XLSX / Markdown trackers
        └── references/
            ├── 01-kickoff-and-charter.md        # Initiation, scope, workplans, team norms
            ├── 02-status-and-governance.md      # RAG dashboards, OKRs, EAC, completion reports
            ├── 03-stakeholders-and-risks.md     # RACI, Power/Impact, comms, 5x5 risk matrix
            ├── 04-workshops-and-meetings.md     # Workshop blueprints & 13 meeting agendas
            ├── 05-executive-and-board.md        # SteerCo, Sounding Board, quarterly board decks
            ├── 06-tracking-schemas.md           # 11 tracker schemas + 2 narrative doc templates
            └── 07-storyline-and-qa.md           # Pyramid principle, action titles & QA gates
```

---

## Example Prompts

- *"Help me draft a project charter and kickoff outline for our ERP migration. We have 16 weeks and 3 departments involved."*
- *"Our API integration slipped by 2 weeks. Turn these raw notes into a 1-page Steering Committee status update with options and a decision request."*
- *"Map out the stakeholders, RACI, and top 5 risks for launching a self-serve B2B onboarding portal."*
- *"Design a 2-hour co-creation workshop agenda to test assumptions for our new pricing tier."*
- *"Generate a starter pack of project tracking spreadsheets (Activity List, Risk/Assumption Log, Change Log, Budget Tracker) for Project Apollo."*

---

## Tracker Scaffolding CLI

Generate ready-to-use CSV, Markdown, or Excel (`.xlsx` when `openpyxl` is installed) project trackers directly from the command line:

```bash
# Generate all 11 operational trackers + 2 narrative Markdown templates
python skills/consulting-pm-toolkit/scripts/generate_trackers.py --project "Project Apollo" --out ./apollo-trackers

# Generate only Initiation ("before") trackers as CSV + Markdown
python skills/consulting-pm-toolkit/scripts/generate_trackers.py --project "Project Apollo" --phase initiate --format csv --out ./apollo-init
```

---

## Why This Skill Works Better Than Ad-Hoc Prompting

| Failure Mode Without Skill | Enforced Behavior With This Skill |
|---|---|
| Jumps straight into task lists without clarifying sponsor goals | Runs a brief Clarification Gate (decision-makers, unspoken motivations, hard constraints) |
| Omits explicit scope boundaries, causing scope creep | Requires paired `In Scope` / `Out of Scope` with concrete boundary examples |
| Plans activities bottom-up by intuition | Works backwards from a `Dummy Deliverable` skeleton to derive workstreams & critical path |
| Uses vague label headings ("Status Update", "Timeline") | Enforces conclusion-first **Action Titles** that pass the Titles-Only Storyline Test |
| Buries delays in prose with no clear ask | Uses RAG coding, quantified impact, concrete options, and `Action \| Owner \| Due Date` Next Steps |

---

## Contributing

Contributions are welcome! If adding new frameworks or templates, keep `SKILL.md` concise (< 250 lines) and place detailed blueprints inside `references/`. Always validate changes against real pressure scenarios before opening a PR.

## License

MIT — see [LICENSE](LICENSE).
