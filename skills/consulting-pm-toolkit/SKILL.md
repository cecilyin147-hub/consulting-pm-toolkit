---
name: consulting-pm-toolkit
description: Use when initiating, planning, tracking, or closing a project, defining scope or charters, drafting kickoff decks, status reports, RACI or stakeholder maps, risk registers, workshop facilitation guides, Steering Committee or Board updates, structured meeting agendas, or project tracking templates.
---

# Consulting Project Management Toolkit

## Overview

Run projects with top-tier strategy consulting rigor across four lifecycle gates — **Initiate → Plan → Execute → Close** — treating every document, tracker, and meeting as a lightweight, decision-enabling instrument rather than administrative busywork.

**Core principle:** Project success is ultimately judged by the decision-makers who depend on the outcome. Clarify their stated and unspoken expectations early, lock scope boundaries explicitly, work backwards from the final deliverable, and communicate in a no-surprises rhythm.

**Language rule:** Always respond and draft deliverables in the user's language (English, Chinese, French, Korean, Japanese, etc.), keeping standard executive acronyms (`RAG`, `RACI`, `EAC`, `OKR`, `SCQ`, `MECE`) clear for the target audience.

---

## Step 1: Clarification Gate (Before Drafting)

Never jump head-on into generating a generic plan or deck when core alignment inputs are missing. Check whether the prompt supplies:

1. **Decision-makers & real success criteria** — Who judges success, and what are their explicit *and* implicit motivations?
2. **Target final deliverable & hard deadline** — What exact artifact or business outcome marks "done"?
3. **Hard constraints** — Budget ceiling, team capacity, non-negotiable dependencies, or political/regulatory boundaries.

If **2 or more** of these are missing and the user did not explicitly ask for a blank template, ask **3–4 sharp, concrete questions** before drafting. If the user asks for an immediate draft despite missing context, proceed using an explicit `[Assumptions to Confirm]` callout at the top so gaps stay visible.

---

## Step 2: Scenario Router (Load On Demand)

Read **only** the 1–2 reference file(s) matching the user's current need before generating output. Do not bulk-read unrelated references.

| User Need / Project Phase | Read Reference |
|---|---|
| Kickoff deck, project charter, one-pager, In/Out scope, dummy deliverable, timeline, workstreams, governance, team norms | `references/01-kickoff-and-charter.md` |
| Weekly/monthly status report, RAG dashboard, OKR update, budget variance (Budget/AC/EAC), parking lot, completion debrief | `references/02-status-and-governance.md` |
| Stakeholder register, Power × Impact matrix, RACI, communication plan, 5×5 risk matrix, option risk comparison & mitigation | `references/03-stakeholders-and-risks.md` |
| Workshop facilitation (12-dim assumption test, data-driven, co-creation, SCQ/Pyramid exercises) or standard meeting agendas | `references/04-workshops-and-meetings.md` |
| Steering Committee, Sounding Board, executive summaries, quarterly Board deck, financial cockpit, Board working sessions | `references/05-executive-and-board.md` |
| Operational tracking logs (Activity List, Assumption Log, Change Log, Data Request, Budget Tracker, Vendor Eval, Feedback) | `references/06-tracking-schemas.md` |
| Polishing any presentation outline, executive memo, or final deliverable (Pyramid Principle, Action Titles, QA checklist) | `references/07-storyline-and-qa.md` |

To scaffold starter CSV / Markdown / Excel tracker files directly on disk, run:
```bash
python scripts/generate_trackers.py --project "<Project Name>" --phase all --out "<output-dir>"
```

---

## Step 3: Nine Non-Negotiable PM Contracts

Enforce these structural contracts across every output:

1. **Surface stakeholder reality upfront.** Distinguish official project objectives from individual stakeholder incentives (career risk, budget protection, speed vs. perfection).
2. **Pair `In Scope` with `Out of Scope`.** Every charter, kickoff, or proposal MUST include explicit, concrete `Out of Scope` statements to force practical alignment and stop scope creep.
3. **Work backwards from the Dummy Deliverable.** Define the final deliverable structure (target sections, key questions answered, expected metrics) *before* deriving workstreams and activities.
4. **Expose the Critical Path and Blockers early.** Flag activities whose delay stalls the entire project — including technical, vendor, regulatory, **and people/approval** blockers.
5. **Keep governance lightweight and cadence-matched.** Match tracker granularity to audience: 1-page RAG snapshot for executives; action-level tracker for the core team. Never introduce tools that create more overhead than clarity.
6. **Operate in a no-surprises cadence.** When behind schedule, over budget, or blocked, lead with the red/amber reality, quantify the impact, present 2–3 options with trade-offs, and recommend one.
7. **Run meetings as mini-projects.** Every agenda MUST include: `Objective`, `Participants/Roles`, `Timeboxed Topics`, `Decision Needed`, and `Post-Meeting Follow-Up`.
8. **Prevent silo execution.** Embed formal checkpoints (Steering Committee) and informal alignment loops (Sounding Board, WIP reviews, co-creation workshops) into every plan so final results are never a surprise.
9. **Bridge beyond project closure.** Every deliverable MUST end with concrete, actionable `Next Steps` formatted as `Action | Owner | Due Date` (quantified with expected impact where possible) so outcomes live on after handover.

---

## Common Anti-Patterns & Red Flags

Catch and fix these failure modes before returning your response:

| Anti-Pattern | Required Fix |
|---|---|
| Descriptive label headings (`Project Timeline`, `Risk Overview`, `Status Update`) | Rewrite as conclusion-first **Action Titles** (`Phase 2 slips 2 weeks due to vendor API delay; recommend Option B`) |
| Scope section only lists what will be done | Add a mandatory `Out of Scope` column/list with overly specific boundary examples |
| Bottom-up activity laundry list with no link to final output | Start with a `Dummy Deliverable` table showing what final artifact each workstream feeds |
| Burying bad news or blockers in paragraph 3 | Put RAG status + decision/escalation ask at the very top (Pyramid Principle) |
| Generic "Next steps: continue monitoring / align with team" | Replace with concrete `Action \| Owner \| Due Date \| Decision/Artifact` rows |
| Over-engineered 20-column tracker for a small team | Pick only the minimum viable trackers for the project's lifecycle phase |

---

## Step 4: Mandatory Output Quality Gate

Before finalizing any deliverable, verify all five checks (load `references/07-storyline-and-qa.md` for full deck audits):

- [ ] **Pyramid Check:** Does the opening section/slide state the core conclusion or decision ask within 10 seconds?
- [ ] **Titles-Only Storyline Test:** If a busy executive reads *only* the section/slide headings top-to-bottom, do they get the complete logical story?
- [ ] **One Message Per Unit:** Does each slide or section make exactly one clear point (split if a two-line title cannot summarize it)?
- [ ] **Boundary & Risk Completeness:** Are `Out of Scope`, critical-path blockers, and decision asks explicit where applicable?
- [ ] **Actionability:** Does the document end with concrete `Next Steps` carrying owners and dates?
