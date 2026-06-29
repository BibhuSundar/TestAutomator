import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Crew, Process
from tasks.requirement_tasks import create_requirement_task
from tasks.planning_tasks import create_planning_task
from tasks.designer_tasks import create_designer_task
from tasks.automator_tasks import create_automator_task
from tasks.code_review_tasks import create_code_review_task
from tasks.test_execution_tasks import create_test_execution_task
from tasks.test_report_tasks import create_test_report_task


def read_data_files() -> str:
    data_dir = Path(os.getenv("INPUT_DATA_DIR", "data"))
    if not data_dir.exists():
        return "No data directory found."
    content_parts = []
    for f in sorted(data_dir.iterdir()):
        if not f.is_file():
            continue
        ext = f.suffix.lower()
        try:
            if ext == ".pdf":
                import pdfplumber
                text = ""
                with pdfplumber.open(f) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() or ""
            elif ext == ".docx":
                from docx import Document
                doc = Document(f)
                text = "\n".join(p.text for p in doc.paragraphs)
            elif ext == ".xlsx":
                import openpyxl
                wb = openpyxl.load_workbook(f, read_only=True)
                rows = []
                for sheet in wb.worksheets:
                    for row in sheet.iter_rows(values_only=True):
                        rows.append("\t".join(str(c) for c in row if c is not None))
                text = "\n".join(rows)
            else:
                text = f.read_text(encoding="utf-8")
        except Exception as e:
            text = f"[Error reading {f.name}: {e}]"
        content_parts.append(f"=== File: {f.name} ===\n{text}\n")
    if not content_parts:
        return "No input files found."
    return "\n\n".join(content_parts)


AGENT_INFO = {
    "Requirement Agent": {
        "role": "Requirement Analyst",
        "input": "PRD/BRD/SRS/user story files from data/ folder",
        "output": "Structured requirements JSON + Requirement Traceability Matrix (RTM)",
    },
    "Planning Agent": {
        "role": "Test Planning Strategist",
        "input": "Structured requirements from Requirement Agent",
        "output": "Test plan, strategy, scope, effort estimation, risk assessment, schedule",
    },
    "Designer Agent": {
        "role": "Test Designer",
        "input": "Test plan + structured requirements from Planning Agent",
        "output": "Test scenarios, manual/API/UI test cases, RTM, automation candidates",
    },
    "Automator Agent": {
        "role": "Test Automator",
        "input": "Approved test cases + automation candidates from Designer Agent",
        "output": "Playwright/API automation scripts, POM classes, config files, test suites",
    },
    "Code Review Agent": {
        "role": "Code Reviewer",
        "input": "Automation scripts from Automator Agent",
        "output": "Code review report, quality score, security findings, pass/fail decision",
    },
    "Test Lab Agent": {
        "role": "Test Lab Engineer",
        "input": "Approved automation scripts + test cases from Code Review Agent",
        "output": "Execution results, logs, screenshots, failure classification, defect candidates",
    },
    "Test Report Agent": {
        "role": "Test Reporting & Release Analyst",
        "input": "Execution results from Test Lab Agent",
        "output": "Test summary, quality metrics, go/no-go recommendation, executive report",
    },
}


class TestAutomatorOrchestrator:
    def __init__(self):
        print("=" * 70)
        print("  TESTAUTOMATOR - MULTI-AGENT TEST AUTOMATION ORCHESTRATOR")
        print("=" * 70)
        print()
        print("  Pipeline: Requirement → Planning → Designer → Automator → Code Review → Test Lab → Test Report")
        print()

        self.agent_tasks = [
            ("Requirement Agent", create_requirement_task()),
            ("Planning Agent", create_planning_task()),
            ("Designer Agent", create_designer_task()),
            ("Automator Agent", create_automator_task()),
            ("Code Review Agent", create_code_review_task()),
            ("Test Lab Agent", create_test_execution_task()),
            ("Test Report Agent", create_test_report_task()),
        ]

        self.crew = Crew(
            agents=[task.agent for _, task in self.agent_tasks],
            tasks=[task for _, task in self.agent_tasks],
            process=Process.sequential,
            verbose=True,
        )

    def run(self) -> str:
        print("-" * 70)
        print("  ▸ Reading Input Data Files")
        print("-" * 70)
        print()

        data_content = read_data_files()
        print(f"  Loaded {len(data_content)} characters from data/ files")
        print()

        for i, (name, _) in enumerate(self.agent_tasks, 1):
            info = AGENT_INFO[name]
            print(f"  ┌─────────────────────────────────────────────────────────────────┐")
            print(f"  │  AGENT {i:<2d}: {name:<52s}│")
            print(f"  │  Role: {info['role']:<56s}│")
            print(f"  ├─────────────────────────────────────────────────────────────────┤")
            print(f"  │  INPUT  → {info['input']:<56s}│")
            print(f"  │  OUTPUT → {info['output']:<56s}│")
            print(f"  └─────────────────────────────────────────────────────────────────┘")
            print()

        print("-" * 70)
        print("  ▸ Starting Sequential Pipeline Execution")
        print("-" * 70)
        print()

        return self.crew.kickoff(inputs={"data_content": data_content})
