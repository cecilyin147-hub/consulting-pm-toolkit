<div align="center">

**English** · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

<br/>

<img src="assets/hero-banner.svg" alt="Consulting PM Toolkit — Editorial Banner" width="100%" />

<br/>

# Consulting PM Toolkit

**Boardroom-ready project management for Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, and Antigravity.**  
9 MBB principles. 7 on-demand playbooks. 13 operational trackers. Zero generic PM slop.

<p>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-Open_Spec-1B365D?style=flat-square" alt="Agent Skills Open Spec"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-166534?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/Playbooks-7_On--Demand-4A4843?style=flat-square" alt="7 On-Demand Playbooks"/>
  <img src="https://img.shields.io/badge/Trackers-13_CLI_Templates-4A4843?style=flat-square" alt="13 CLI Templates"/>
  <img src="https://img.shields.io/badge/Languages-EN_|_ZH_|_FR_|_KO_|_JA-1B365D?style=flat-square" alt="5 Languages"/>
  <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Patreon-Support_Cecil-FF424D?style=flat-square&logo=patreon&logoColor=white" alt="Support on Patreon"/></a>
</p>

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

</div>

---

## Why This Exists

Ask a default AI assistant for a project plan or Steering Committee update and you get polite filler: vague label headings (`"Status Update"`), bottom-up task laundry lists, missing scope exclusions, buried delays, and zero owners.

**Consulting PM Toolkit** encodes the discipline of top-tier strategy consulting into a lightweight, progressive-disclosure Agent Skill — so every charter, status dashboard, RACI matrix, workshop guide, and Board deck is built for executive decisions.

<p align="center">
  <img src="assets/before-after.svg" alt="Before and After Comparison" width="100%" />
</p>

---

## Sample Output: 1-Page Executive RAG Snapshot

Under real pressure (*"Vendor API is 2 weeks late, VP hates bad news, SteerCo starts in 2 hours"*), the skill refuses to hide risks, surfaces missing assumptions upfront, frames 3 quantified recovery options, locks `Out of Scope` guardrails, and closes with `Action | Owner | Due Date`.

<p align="center">
  <img src="assets/rag-dashboard-preview.svg" alt="Sample 1-Page RAG Status Dashboard" width="100%" />
</p>

---

## Installation

### One-Line Install (Recommended)

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

<details>
<summary><strong>Manual Install by Agent Host (Claude Code, Cursor, Codex, Copilot, Gemini CLI, Antigravity)</strong></summary>

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git
```

| Agent Host | Destination Path | Command |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/` |
| **Codex / Gemini CLI / Copilot / Antigravity** | `~/.agents/skills/` | `mkdir -p ~/.agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/` |
| **Cursor / Project-Local** | `.agents/skills/` | `mkdir -p .agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/` |

</details>

---

## Progressive Disclosure Architecture

`SKILL.md` stays under **95 lines** so it never bloats your context window. When triggered, the router reads **only the 1–2 playbooks** needed for your exact task.

<p align="center">
  <img src="assets/architecture-map.svg" alt="Progressive Disclosure Architecture" width="100%" />
</p>

### What's Inside the 7 Playbooks

| Module | File | Core Frameworks & Deliverables |
|---|---|---|
| **01. Kickoff & Charter** | [`01-kickoff-and-charter.md`](skills/consulting-pm-toolkit/references/01-kickoff-and-charter.md) | 6-block Kickoff arc, 1-page Project Charter, `In Scope` / `Out of Scope` alignment, Dummy Deliverable backward planning, Ways of Working |
| **02. Status & Governance** | [`02-status-and-governance.md`](skills/consulting-pm-toolkit/references/02-status-and-governance.md) | 1-page RAG Dashboard (Time / Cost / Quality & Scope), OKR tracker, Budget/AC/EAC variance, Parking Lot, Completion & Debrief Report |
| **03. Stakeholders & Risks** | [`03-stakeholders-and-risks.md`](skills/consulting-pm-toolkit/references/03-stakeholders-and-risks.md) | Stakeholder Register, Influence × Impact Matrix, Social Styles, strict single-`A` RACI, Communication Plan, 5×5 Likelihood × Impact Risk Matrix |
| **04. Workshops & Meetings** | [`04-workshops-and-meetings.md`](skills/consulting-pm-toolkit/references/04-workshops-and-meetings.md) | 5-step meeting discipline, 12-Dimension Assumption Testing, Data-Driven & Co-Creation Workshops, SCQ/Pyramid exercises, 13 Standard Meeting Agendas |
| **05. Executive & Board** | [`05-executive-and-board.md`](skills/consulting-pm-toolkit/references/05-executive-and-board.md) | Sounding Board vs. SteerCo vs. Board playbooks, 3 Executive Summary patterns, Quarterly Board Cockpit (SaaS & Traditional), Working Sessions |
| **06. Operational Trackers** | [`06-tracking-schemas.md`](skills/consulting-pm-toolkit/references/06-tracking-schemas.md) | Standardized schemas for 11 tracking logs (Activity, Assumption, Change, Data Request, Budget, Vendor Eval, Feedback) + 2 narrative templates |
| **07. Storyline & QA** | [`07-storyline-and-qa.md`](skills/consulting-pm-toolkit/references/07-storyline-and-qa.md) | Pyramid Principle, Action Titles (Voice-Over Test), Titles-Only Storyline Test, One Message Per Unit, Content & Formatting Checklists |

---

## Try These Prompts

> **Kickoff & Scope**  
> *"Draft a 1-page Project Charter and Kickoff deck outline for our 16-week ERP migration across Finance, Supply Chain, and IT. Force explicit Out-of-Scope boundaries."*

> **High-Pressure Escalation**  
> *"Our vendor API slipped 2 weeks, threatening Q3 go-live. Turn these rough notes into a 1-page RED Steering Committee update with 3 recovery options and a clear ask."*

> **Stakeholders & Risks**  
> *"Map the top 10 stakeholders on an Influence × Impact matrix, build a RACI table, and score the top 6 risks on a 5×5 matrix for our B2B self-serve onboarding launch."*

> **Workshop Design**  
> *"Design a 2-hour 12-dimension Assumption Testing workshop agenda for our new enterprise pricing tier, including facilitation rules and timeboxes."*

---

## CLI Tracker Generator (13 Files in One Command)

Scaffold ready-to-use **CSV**, **Markdown**, or styled **Excel (`.xlsx`)** trackers directly from the terminal (zero external dependencies for CSV/Markdown; optional `openpyxl` for styled `.xlsx`):

```bash
# Generate all 11 operational logs + 2 narrative Markdown templates
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Project Apollo" --phase all --format csv --out ./apollo-trackers

# Generate styled Excel (.xlsx) files for the Execute phase only
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Project Apollo" --phase execute --format xlsx --out ./apollo-xlsx
```

---

## Multilingual Support

- **Documentation:** Available in [English](README.md), [简体中文](README.zh-CN.md), [Français](README.fr.md), [한국어](README.ko.md), and [日本語](README.ja.md).
- **Native Output:** Prompt the agent in any language — the skill automatically produces native-language deliverables while preserving executive rigor and standard consulting terminology.

---

## 📊 Project Statistics

<div align="center">

<p>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/stargazers"><img src="https://img.shields.io/github/stars/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Stars"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/network/members"><img src="https://img.shields.io/github/forks/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Forks"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/issues"><img src="https://img.shields.io/github/issues/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="GitHub Issues"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/commits/main"><img src="https://img.shields.io/github/last-commit/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=166534" alt="Last Commit"/></a>
  <img src="https://img.shields.io/github/repo-size/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="Repo Size"/>
</p>

<a href="https://www.star-history.com/#cecilyin147-hub/consulting-pm-toolkit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" width="100%" />
  </picture>
</a>

</div>

---

## 🎁 Support This Project

If **Consulting PM Toolkit** saves you hours of executive prep, please consider giving the repository a **Star** — or supporting Cecil via **Patreon** (Global) or **WeChat** (China) to fund ongoing open-source updates!

<div align="center">

| 🌍 Global · Patreon | 🇨🇳 China · WeChat Reward |
| :---: | :---: |
| <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Become_a_Patron-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Become a Patron on Patreon"/></a><br/><br/>[patreon.com/c/cecilyin](https://www.patreon.com/c/cecilyin)<br/><br/>*Monthly or one-time support via card / PayPal* ☕ | <img src="assets/wechat-reward.jpg" alt="WeChat Reward Code - Cecil" width="200" /><br/>*Scan with WeChat to buy me a coffee* ☕ |

</div>

---

## Contributing & License

Pull requests are welcome. Keep `SKILL.md` under 120 lines, place detailed blueprints inside `references/`, and verify behavioral changes against pressure scenarios before submitting.

Released under the [MIT License](LICENSE).
