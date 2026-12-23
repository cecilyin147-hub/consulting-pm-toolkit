#!/usr/bin/env python3
"""Scaffold consulting-grade project management trackers (CSV, Markdown, or XLSX).

Zero external dependencies for CSV and Markdown output.
Install `openpyxl` for styled Excel (.xlsx) output.

Usage:
    python generate_trackers.py --project "Project Apollo" --out ./apollo-trackers
    python generate_trackers.py --project "Project Apollo" --phase initiate --format csv --out ./init
    python generate_trackers.py --project "Project Apollo" --phase all --format xlsx --out ./xlsx-pack
"""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path
import re
import sys
from typing import Dict, List, Tuple

# (slug, phase, title, columns, sample_row)
TRACKERS: List[Tuple[str, str, str, List[str], List[str]]] = [
    (
        "A1_activity_list",
        "initiate",
        "Activity List & Workplan",
        [
            "ID",
            "Workstream",
            "Activity / Deliverable",
            "Owner",
            "Dependencies",
            "Critical Path (Y/N)",
            "Start Date",
            "Due Date",
            "Priority",
            "Status",
            "Notes / Blocker",
        ],
        [
            "WS1-01",
            "WS1: Diagnostic",
            "Draft Dummy Deliverable & align with sponsor",
            "Project Lead",
            "None",
            "Y",
            date.today().isoformat(),
            "",
            "High",
            "In Progress",
            "Gate for locking data requests",
        ],
    ),
    (
        "A2_assumption_log",
        "initiate",
        "Assumption Log",
        [
            "ID",
            "Category",
            "Assumption Statement",
            "Impact if Wrong",
            "Validation Method",
            "Owner",
            "Target Check Date",
            "Status",
        ],
        [
            "ASM-01",
            "Data / Technical",
            "Historical transaction data is available at weekly SKU granularity",
            "High - delays baseline model by 2 weeks",
            "Sample extract review with IT",
            "Analytics Lead",
            "",
            "Open",
        ],
    ),
    (
        "A3_communication_plan",
        "initiate",
        "Communication Plan",
        [
            "Audience / Stakeholder",
            "Purpose / Key Message",
            "Channel / Format",
            "Frequency",
            "Timing",
            "Owner",
        ],
        [
            "Steering Committee",
            "RAG status, key decisions, blocker escalation",
            "5-slide deck + 45-min SteerCo",
            "Bi-weekly",
            "Alternate Thursdays 14:00",
            "Project Lead",
        ],
    ),
    (
        "A4_data_request_log",
        "initiate",
        "Data Request Log",
        [
            "ID",
            "Workstream",
            "Data Requested (Metrics, Scope, Period)",
            "Business Rationale",
            "Data Provider",
            "Requester",
            "Requested Date",
            "Due Date",
            "Status",
            "Storage Link",
        ],
        [
            "DR-01",
            "WS1: Diagnostic",
            "Last 24 months P&L by business unit (CSV/XLSX)",
            "Needed for cost baseline slide in Dummy Deliverable",
            "Finance Controller",
            "Analyst",
            date.today().isoformat(),
            "",
            "Requested",
            "",
        ],
    ),
    (
        "A5_stakeholder_register",
        "initiate",
        "Stakeholder Register",
        [
            "Stakeholder",
            "Title / Org",
            "Project Role",
            "Influence (H/M/L)",
            "Impact (H/M/L)",
            "Engagement Strategy",
            "Stated & Unspoken Motivations",
            "Social Style",
            "Relationship Owner",
            "Contact",
        ],
        [
            "Executive Sponsor",
            "VP Operations",
            "Accountable Decision-Maker",
            "High",
            "High",
            "Manage Closely",
            "Stated: 10% OpEx savings; Unspoken: zero service disruption in Q4",
            "Driver",
            "Project Lead",
            "",
        ],
    ),
    (
        "B1_budget_and_expense_tracker",
        "execute",
        "Budget & Expense Tracker",
        [
            "ID",
            "Category",
            "Line Item",
            "Vendor / Resource",
            "Planned Budget",
            "Committed / PO",
            "Actual Spend (AC)",
            "Forecast Remaining",
            "Estimate at Completion (EAC)",
            "Variance (Budget - EAC)",
            "Status",
            "Notes",
        ],
        [
            "BUD-01",
            "External Research",
            "Customer survey panel (n=300)",
            "Research Vendor A",
            "15000",
            "12000",
            "6000",
            "8500",
            "14500",
            "500",
            "Green",
            "Within baseline tolerance",
        ],
    ),
    (
        "B2_change_log",
        "execute",
        "Change Request Log",
        [
            "CR-ID",
            "Date Raised",
            "Raised By",
            "Change Description",
            "Dimension (Scope/Time/Cost)",
            "Quantified Impact",
            "Mitigation / Trade-off",
            "Approver",
            "Decision",
            "Decision Date",
        ],
        [
            "CR-01",
            date.today().isoformat(),
            "Regional Director",
            "Add Region B into Phase 1 pilot",
            "Scope & Time",
            "+3 weeks schedule, +$12k budget",
            "Recommend deferring Region B to Phase 2",
            "Steering Committee",
            "Pending",
            "",
        ],
    ),
    (
        "B3_meeting_action_log",
        "execute",
        "Meeting Decisions & Action Log",
        [
            "Meeting Date",
            "Meeting Type",
            "Attendees",
            "Key Decisions Made",
            "Action Item",
            "Owner",
            "Due Date",
            "Status",
        ],
        [
            date.today().isoformat(),
            "Kickoff",
            "Core Team + Sponsor",
            "Locked Phase 1 In/Out-of-Scope boundaries",
            "Circulate signed Charter and schedule 8 stakeholder interviews",
            "Project Lead",
            "",
            "Open",
        ],
    ),
    (
        "B4_project_status_milestones",
        "execute",
        "Project Status & Milestone Tracker",
        [
            "ID",
            "Phase / Workstream",
            "Milestone / Key Deliverable",
            "Owner",
            "Baseline Start",
            "Baseline End",
            "Revised End",
            "% Complete",
            "RAG Status",
            "Key Risk / Escalation",
        ],
        [
            "M-01",
            "Initiate",
            "Signed Project Charter & Kickoff Complete",
            "Project Lead",
            date.today().isoformat(),
            "",
            "",
            "25%",
            "Green",
            "None",
        ],
    ),
    (
        "B5_vendor_option_evaluation",
        "execute",
        "Vendor / Option Evaluation Matrix",
        [
            "Criterion",
            "Weight (%)",
            "Option A Score (1-5)",
            "Option A Weighted",
            "Option B Score (1-5)",
            "Option B Weighted",
            "Evidence / Rationale",
        ],
        [
            "Total Cost of Ownership (3-yr)",
            "30%",
            "4",
            "1.20",
            "3",
            "0.90",
            "Option A requires lower integration effort",
        ],
    ),
    (
        "C1_project_feedback_lessons",
        "close",
        "Project Feedback & Lessons Learned",
        [
            "ID",
            "Lifecycle Stage",
            "Category",
            "What Worked Well",
            "What Could Improve",
            "Concrete Recommendation for Next Project",
            "Contributor",
        ],
        [
            "LL-01",
            "Plan",
            "Scope & Alignment",
            "Explicit Out-of-Scope examples prevented mid-sprint creep",
            "Data requests started 1 week too late",
            "Send top-5 data requests on Day 2 before Kickoff",
            "Project Lead",
        ],
    ),
]


def meeting_notes_template(project: str) -> str:
    return f"""# Meeting Notes — {project}

**Date:** {date.today().isoformat()} | **Meeting Type:** [Kickoff / SteerCo / Working Session] | **Facilitator:** [Name]  
**Attendees:** [Names]  
**Meeting Objective:** [Single crisp statement of what this session aimed to align or decide]

## 1. Key Decisions Made
- [Decision 1 — approved by whom]

## 2. Highlights, Risks & Implications
- [Key takeaway or risk — focus on "so what", not a verbatim transcript]

## 3. Action Items (Next Steps)
| Action | Owner | Due Date | Status |
|---|---|---|---|
| [Concrete next step] | [Name] | YYYY-MM-DD | Open |

## 4. Parking Lot / Deferred Items
- [Out-of-scope or follow-up topic — owner & revisit date]
"""


def project_summary_template(project: str) -> str:
    return f"""# Project Completion Summary — {project}

**Date:** {date.today().isoformat()} | **Sponsor:** [Name] | **Project Lead:** [Name]

## 1. Executive Summary
[One concise paragraph: original objective, headline results achieved, quantified business impact, and immediate post-closure handover status.]

## 2. Objectives vs. Actual Outcomes
| Original Charter Objective | Target KPI | Actual Result | Status |
|---|---|---|---|
| [Objective 1] | [Target] | [Actual] | Achieved / Partial / Deferred |

## 3. Final Schedule & Budget Reconciliation
- **Schedule:** Planned [X weeks] vs. Actual [Y weeks] — [1-line driver of any variance]
- **Budget:** Planned [Amount] vs. Actual [Amount] — [1-line driver of any variance]

## 4. Key Deliverables & Permanent Handover
| Deliverable | Location / Link | Permanent Operational Owner |
|---|---|---|
| [Deliverable 1] | [Path / URL] | [Name / Team] |

## 5. Top Lessons Learned
- **Keep doing:** [Practice that drove clarity or speed]
- **Change next time:** [Bottleneck or blind spot to fix early]

## 6. Post-Closure Follow-Through Plan (30 / 60 / 90 Days)
| Action | Owner | Target Date | Quantified Expected Impact |
|---|---|---|---|
| [Action 1] | [Name] | YYYY-MM-DD | [Value / Metric] |
"""


def write_csv(path: Path, columns: List[str], sample_row: List[str]) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerow(sample_row)


def write_markdown_table(path: Path, project: str, title: str, columns: List[str], sample_row: List[str]) -> None:
    header = "| " + " | ".join(columns) + " |"
    sep = "| " + " | ".join(["---"] * len(columns)) + " |"
    row = "| " + " | ".join(sample_row) + " |"
    content = f"# {title} — {project}\n\n{header}\n{sep}\n{row}\n"
    path.write_text(content, encoding="utf-8")


def write_xlsx(path: Path, project: str, title: str, columns: List[str], sample_row: List[str]) -> None:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill

    wb = openpyxl.Workbook()
    ws = wb.active
    safe_title = re.sub(r"[\\/*?:\[\]]+", "-", title).strip()[:31]
    ws.title = safe_title or "Tracker"

    ws["A1"] = f"{title} — {project}"
    ws["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F3864")

    header_fill = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")

    for col_idx, col_name in enumerate(columns, 1):
        cell = ws.cell(row=3, column=col_idx, value=col_name)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    for col_idx, val in enumerate(sample_row, 1):
        cell = ws.cell(row=4, column=col_idx, value=val)
        cell.font = Font(name="Calibri", size=10)
        cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)

    for col_idx, col_name in enumerate(columns, 1):
        sample_val = sample_row[col_idx - 1] if col_idx - 1 < len(sample_row) else ""
        width = max(len(col_name) + 4, min(len(sample_val) + 4, 42), 14)
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = width

    ws.freeze_panes = "A4"
    wb.save(path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold standardized consulting project management trackers."
    )
    parser.add_argument("--project", required=True, help="Project name used in titles and headers")
    parser.add_argument(
        "--phase",
        choices=["initiate", "execute", "close", "all"],
        default="all",
        help="Lifecycle phase subset to generate (default: all)",
    )
    parser.add_argument(
        "--format",
        choices=["csv", "md", "xlsx"],
        default="csv",
        help="Tabular tracker output format (default: csv)",
    )
    parser.add_argument("--out", required=True, help="Output directory path")
    args = parser.parse_args()

    if args.format == "xlsx":
        try:
            import openpyxl  # noqa: F401
        except ImportError:
            print(
                "Error: --format xlsx requires `openpyxl`. Install it via `pip install openpyxl` or use `--format csv` / `--format md`.",
                file=sys.stderr,
            )
            return 1

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    selected = [t for t in TRACKERS if args.phase == "all" or t[1] == args.phase]
    created: List[Path] = []

    for slug, _phase, title, columns, sample_row in selected:
        if args.format == "csv":
            target = out_dir / f"{slug}.csv"
            write_csv(target, columns, sample_row)
        elif args.format == "md":
            target = out_dir / f"{slug}.md"
            write_markdown_table(target, args.project, title, columns, sample_row)
        else:
            target = out_dir / f"{slug}.xlsx"
            write_xlsx(target, args.project, title, columns, sample_row)
        created.append(target)

    # Narrative templates
    if args.phase in ("execute", "all"):
        p = out_dir / "B6_meeting_notes_template.md"
        p.write_text(meeting_notes_template(args.project), encoding="utf-8")
        created.append(p)

    if args.phase in ("close", "all"):
        p = out_dir / "C2_project_summary_template.md"
        p.write_text(project_summary_template(args.project), encoding="utf-8")
        created.append(p)

    print(f"Generated {len(created)} files for '{args.project}' in {out_dir}:")
    for p in created:
        print(f"  - {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
