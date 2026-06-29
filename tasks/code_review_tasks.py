from crewai import Task
from agents.code_review_agent import create_code_review_agent

def create_code_review_task() -> Task:
    agent = create_code_review_agent()
    return Task(
        name="Review Automation Scripts",
        description=(
            "Review the generated automation scripts for quality, compliance, "
            "and execution readiness."
            "\n\n"
            "Check:\n"
            "- Coding standards and naming conventions\n"
            "- Framework architecture (Page Object Model)\n"
            "- Selector quality (getByRole, getByLabel preferred)\n"
            "- Assertions and validation logic\n"
            "- Exception handling and logging\n"
            "- Wait strategies\n"
            "- Code smells, duplication, complexity\n"
            "- Hardcoded secrets, security issues\n"
            "- Test data handling and parameterization\n"
            "\n"
            "Produce a code review report with quality score and pass/fail decision."
        ),
        expected_output=(
            "## Code Review Report\n\n"
            "### Quality Score: X/100\n"
            "### Framework Compliance: ✅/❌\n"
            "### Code Smell Analysis\n"
            "### Security Findings\n"
            "### Performance Recommendations\n"
            "### Refactoring Suggestions\n"
            "### Script Approval Status: PASS/FAIL\n"
            "- Approved scripts\n"
            "- Change requests (if any)"
        ),
        agent=agent,
        output_file="output/Code Review Agent/code_review_report.md",
    )
