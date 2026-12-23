# 06 — Operational Tracker Schemas & Narrative Templates

Use this playbook to create lightweight, standardized project trackers across the **Initiate (Before)**, **Execute (During)**, and **Close (After)** phases. Only deploy the trackers your project genuinely needs — never drown a small team in 11 spreadsheets.

> **Quick Generation:** Run `python scripts/generate_trackers.py --project "<Name>" --phase <initiate|execute|close|all> --format <csv|xlsx|md> --out <dir>` to scaffold ready-to-use files automatically.

---

## Phase A — Initiate & Plan Trackers (5 Logs)

### 1. Activity List & Workplan
| Column | Purpose |
|---|---|
| `ID` | Unique task code (e.g., `WS1-01`) |
| `Workstream` | Parent workstream or phase |
| `Activity / Deliverable` | Concrete action verb + output |
| `Owner` | Single accountable person |
| `Dependencies` | Predecessor task IDs (flag Critical Path with `[CP]`) |
| `Start Date` / `Due Date` | ISO dates (`YYYY-MM-DD`) |
| `Priority` | High / Medium / Low |
| `Status` | Not Started / In Progress / Blocked / Complete |
| `Notes / Blocker` | Short exception note only |

### 2. Assumption Log
| Column | Purpose |
|---|---|
| `ID` | `ASM-01` |
| `Category` | Market / Financial / Technical / Organizational / Timeline |
| `Assumption Statement` | Specific, falsifiable belief |
| `Impact if Wrong` | High / Medium / Low + concrete consequence |
| `Validation Method` | How and when it will be tested |
| `Owner` | Who owns validation |
| `Target Check Date` | Deadline to confirm or refute |
| `Status` | Open / Validated / Invalidated (Action Taken) |

### 3. Communication Plan
| Column | Purpose |
|---|---|
| `Audience / Stakeholder` | Target individual or group |
| `Purpose / Key Message` | Decision, alignment, or awareness |
| `Channel / Format` | Deck, 1-page email, Slack, workshop |
| `Frequency` | Weekly / Bi-weekly / Monthly / Milestone-based |
| `Owner` | Responsible sender/facilitator |
| `Day / Timing` | Fixed slot (e.g., Fridays 15:00) |

### 4. Data Request Log
| Column | Purpose |
|---|---|
| `ID` | `DR-01` |
| `Workstream` | Which analysis needs this data |
| `Data Requested` | Exact metrics, granularity, time period, and format |
| `Business Rationale` | Why it matters (links to Dummy Deliverable) |
| `Provider (Client/Internal)` | Named data custodian |
| `Requester` | Core team contact |
| `Requested Date` / `Due Date` | Track SLA slippage |
| `Status` | Requested / In Progress / Partial / Received / Blocked |
| `Storage Link` | File path or URL once received |

### 5. Stakeholder Register
Columns: `Stakeholder | Title/Org | Project Role | Influence (H/M/L) | Impact (H/M/L) | Engagement Strategy | Motivations & Concerns | Social Style | Relationship Owner | Contact`

---

## Phase B — Execute & Control Trackers (5 Logs + 1 Narrative Doc)

### 6. Budget & Expense Tracker
Columns: `ID | Category | Line Item | Vendor/Resource | Planned Budget | Committed/PO | Actual Spend (AC) | Forecast Remaining | Estimate at Completion (EAC) | Variance (Budget - EAC) | Status | Notes`

### 7. Change Log (Scope / Timeline / Budget Control)
Columns: `CR-ID | Date Raised | Raised By | Change Description | Affected Dimension (Scope/Time/Cost) | Quantified Impact | Mitigation / Trade-off | Approver (SteerCo) | Decision (Pending/Approved/Rejected) | Decision Date`

### 8. Meeting Notes & Action Tracker (Tabular Log)
Columns: `Meeting Date | Meeting Type | Attendees | Key Decisions Made | Action Item | Owner | Due Date | Status`

### 9. Project Status & Milestone Tracker (Gantt-Ready)
Columns: `ID | Phase / Workstream | Milestone / Task | Owner | Baseline Start | Baseline End | Revised End | % Complete | RAG Status | Key Risk / Escalation`

### 10. Vendor / Option Evaluation Matrix
Columns: `Criterion | Weight (%) | Option/Vendor A (Score 1–5) | Option A Weighted | Option/Vendor B (Score 1–5) | Option B Weighted | Evidence / Rationale`
*(Include total weighted score row + non-negotiable pass/fail knock-out criteria at top.)*

### Narrative Template B1: Meeting Minutes (`.md` / `.docx`)
```markdown
# Meeting Notes: [Meeting Title]
**Date:** YYYY-MM-DD | **Facilitator:** [Name] | **Attendees:** [Names] | **Objective:** [1 line]

## 1. Key Decisions Made
- [Decision 1 — approved by whom]

## 2. Discussion Highlights & Open Risks
- [Concise bullet — focus on implications, not a transcript]

## 3. Action Items (Next Steps)
| Action | Owner | Due Date | Status |
|---|---|---|---|
| ... | ... | ... | Open |

## 4. Parking Lot / Deferred Topics
- [Topic — owner & revisit date]
```

---

## Phase C — Close & Debrief Trackers (1 Log + 1 Narrative Doc)

### 11. Project Feedback & Lessons Learned Log
Columns: `ID | Lifecycle Stage | Category (Scope/Comms/Execution/Tooling/Team) | What Worked Well | What Could Improve | Concrete Recommendation for Future Projects | Contributor`

### Narrative Template C1: Project Summary / Completion Brief (`.md` / `.docx`)
Sections:
1. **Executive Summary** (1 paragraph: original goal, outcome delivered, headline impact)
2. **Objectives vs. Actual Results** (scorecard table with quantified metrics)
3. **Final Schedule & Budget Summary** (planned vs. actual + variance drivers)
4. **Key Deliverables & Permanent Owners** (handover register)
5. **Top 3–5 Lessons Learned**
6. **Post-Project Action Plan** (`Action | Owner | Target Date | Expected Value`)
