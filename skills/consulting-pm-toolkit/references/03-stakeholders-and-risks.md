# 03 — Stakeholder Management & Risk Governance

Use this playbook to map decision-makers and influencers, clarify ownership via RACI, design targeted communication plans, and quantify/mitigate project risks.

---

## 1. Four-Step Stakeholder Management Process

1. **Identify:** Cast a wide net of everyone affected by or able to block the project, then prioritize the **top 5–15 critical stakeholders**.
2. **Analyze & Classify:** Map each stakeholder's **Influence** (power to approve, fund, or block) × **Impact** (how strongly the project changes their world), plus their **unspoken motivations** and communication style.
3. **Plan Engagement:** Define tailored message, channel, frequency, and a single relationship owner for each priority stakeholder.
4. **Implement & Monitor:** Track engagement sentiment continuously; adjust frequency or involve skeptics early via informal sounding boards.

### Stakeholder Register Template
| Stakeholder | Title / Team | Project Role | Influence (H/M/L) | Impact (H/M/L) | Stated & Unspoken Motivations / Concerns | Relationship Owner |
|---|---|---|---|---|---|---|
| [Name] | [Role] | Sponsor / Blocker / User | High | High | Stated: efficiency; Unspoken: fears losing team headcount | [PM / Lead] |

---

## 2. Influence × Impact Matrix (Engagement Strategy)

```text
                  HIGH IMPACT                     LOW IMPACT
HIGH INFLUENCE  | MANAGE CLOSELY                | MAINTAIN CONFIDENCE
                | Co-create, 1-on-1 pre-briefs, | Keep satisfied, high-level exec
                | SteerCo seat, zero surprises  | updates, check before big shifts
----------------+-------------------------------+-------------------------------
LOW INFLUENCE   | KEEP INFORMED                 | MONITOR & RESPOND
                | Regular updates, workshops,   | Lightweight broadcast / town hall,
                | gather usability feedback     | escalate only if impact rises
```

### Communication Style Adaptation (Social Styles)
- **Driver (results/speed-focused):** Lead with bottom line, options, ROI, and crisp timeboxes.
- **Analytic (data/rigor-focused):** Provide methodology, assumptions, data sources, and pre-read appendices.
- **Amiable (consensus/people-focused):** Emphasize team impact, change support, and informal 1-on-1 alignment.
- **Expressive (vision/big-picture-focused):** Connect to strategic story, customer narrative, and bold outcomes.

---

## 3. RACI Matrix (Eliminating Ownership Ambiguity)

- **R — Responsible:** Does the work (at least one per deliverable).
- **A — Accountable:** Single final decision-maker / approver (**strictly ONE `A` per row** — two `A`s means nobody is accountable).
- **C — Consulted:** Provides two-way input *before* the deliverable is finalized.
- **I — Informed:** Updated one-way *after* decisions or milestones complete.

| Phase | Deliverable / Task | Sponsor | Project Lead | WS Owner | IT / Legal SME | End-User Rep |
|---|---|---|---|---|---|---|
| Initiate | Project Charter & Scope Sign-off | A | R | C | C | I |
| Plan | Data Integration Architecture | I | C | A | R | I |
| Execute | Pilot Rollout Readiness | I | A | R | C | C |

### Stakeholder Communication Plan
| Audience / Stakeholder | Communication Purpose | Format / Channel | Frequency | Owner |
|---|---|---|---|---|
| Steering Committee | Decisions, RAG status, escalations | 5-slide deck + 45-min meeting | Bi-weekly | Project Lead |
| Core Team | Task progress, blockers, WIP review | 30-min standup + tracker | 2× / week | Project Lead |
| Broader Organization | Awareness & change milestones | 1-page email / Town Hall | Monthly | Sponsor + PM |

---

## 4. Risk Management & 5×5 Scoring Matrix

Focus on the **top 5–10 material risks** rather than an exhaustive 50-row spreadsheet. Explicitly cover four risk categories: **Technical**, **Vendor/External**, **Regulatory/Compliance**, and **People/Organizational** (stakeholder resistance, key-person dependency, slow approvals).

### 5×5 Risk Severity Matrix (Likelihood × Impact)

| Likelihood \ Impact | 1: Negligible | 2: Marginal | 3: Serious | 4: Major | 5: Catastrophic |
|---|---|---|---|---|---|
| **5: Frequent** | Serious | Severe | Severe | **Critical** | **Critical** |
| **4: Likely** | Serious | Disruptive | Severe | Severe | **Critical** |
| **3: Occasional** | Serious | Serious | Disruptive | Severe | Severe |
| **2: Remote** | Controlled | Serious | Serious | Disruptive | Severe |
| **1: Unlikely** | Controlled | Controlled | Serious | Serious | Serious |

- **Critical / Severe:** Mandatory active mitigation plan, named executive owner, and weekly SteerCo tracking.
- **Disruptive / Serious:** Documented contingency plan and bi-weekly PM monitoring.
- **Controlled:** Log and review at stage gates only.

### Risk Assessment & Mitigation Register
| ID | Risk Description (Cause → Consequence) | Category | L (1–5) | I (1–5) | Rating | Preventive Mitigation (Before) | Contingency Plan (If Triggered) | Owner |
|---|---|---|---|---|---|---|---|---|
| R-01 | Legacy ERP data export lacks clean customer IDs → delays model by 3 weeks | Technical | 4 | 4 | Severe | Run sample extract in Week 1; agree manual mapping rules | Scope Phase 1 to top 80% accounts with clean IDs | [Name] |

### Option-Level Risk Comparison (For Decision Meetings)
When comparing strategic options (e.g., *Build In-House vs. Buy SaaS vs. Hybrid*), pair each option with its **Top 2–3 Risks, Severity, and Concrete Mitigation** so decision-makers evaluate risk-adjusted trade-offs rather than optimistic upside alone.
