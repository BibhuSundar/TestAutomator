from crewai import Task
from agents.test_report_agent import create_test_report_agent

def create_test_report_task() -> Task:
    agent = create_test_report_agent()
    return Task(
        name="Generate Test Reports and Release Recommendation",
        description=(
            "Review all execution results and generate comprehensive test reports "
            "with quality metrics and release readiness assessment."
            "\n\n"
            "Generate:\n"
            "- Test Execution Report (comprehensive)\n"
            "- Test Summary Report (pass/fail/blocked/skipped counts)\n"
            "- Failure Analysis Report\n"
            "- Defect Report\n"
            "- Requirement Coverage Report (percentage)\n"
            "- Automation Coverage Report (percentage)\n"
            "- Quality Metrics Dashboard (pass rate, defect density, execution success rate)\n"
            "- Trend Analysis\n"
            "- Release Readiness Report with Go/No-Go recommendation\n"
            "- Executive Summary for stakeholders"
        ),
        expected_output=(
            "## Final Test Report\n\n"
            "### Executive Summary\n"
            "### Test Summary\n| Metric | Value |\n"
            "### Requirement Coverage: X%\n"
            "### Automation Coverage: X%\n"
            "### Quality Metrics\n- Pass Rate: X%\n- Defect Density: X/TC\n"
            "- Execution Success Rate: X%\n"
            "### Failure Analysis\n### Defect Report\n"
            "### Release Readiness: GO / NO-GO\n"
            "### Recommendations\n"
            "### Stakeholder Summary"
        ),
        agent=agent,
        output_file="output/Test Report Agent/final_report.md",
    )
