from crewai import Task
from agents.test_execution_agent import create_test_execution_agent

def create_test_execution_task() -> Task:
    agent = create_test_execution_agent()
    return Task(
        name="Execute Test Suites",
        description=(
            "Review the approved test cases and automation scripts. Execute the "
            "test suites and record results."
            "\n\n"
            "Identify and execute:\n"
            "- Smoke test suite\n"
            "- Sanity test suite\n"
            "- Regression test suite\n"
            "- API test suite\n"
            "- UI test suite\n"
            "- Integration test suite\n"
            "\n"
            "For each test case, record:\n"
            "- Execution status (Pass, Fail, Blocked, Skipped, Not Executed)\n"
            "- Execution evidence (logs, screenshots if applicable)\n"
            "\n"
            "Classify failures as:\n"
            "- Application defect\n"
            "- Automation issue\n"
            "- Environment issue\n"
            "- Test data issue\n"
            "\n"
            "Generate defect candidates and execution summary."
        ),
        expected_output=(
            "## Test Execution Report\n\n"
            "### Execution Summary\n| Suite | Total | Pass | Fail | Blocked | Skipped |\n"
            "### Detailed Results\n| TC ID | Status | Evidence | Failure Type |\n"
            "### Failure Classification\n- Application Defects: X\n- Automation Issues: X\n"
            "- Environment Issues: X\n- Test Data Issues: X\n"
            "### Defect Candidates\n### Execution Metrics\n### Test Artifacts Summary"
        ),
        agent=agent,
        output_file="output/Test Lab Agent/execution_results.md",
    )
