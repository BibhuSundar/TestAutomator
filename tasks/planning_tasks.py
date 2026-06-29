from crewai import Task
from agents.planning_agent import create_planning_agent

def create_planning_task() -> Task:
    agent = create_planning_agent()
    return Task(
        name="Create Test Plan and Strategy",
        description=(
            "Review the structured requirements from the previous step and create a "
            "comprehensive test plan and test strategy."
            "\n\n"
            "Include:\n"
            "- Testing Scope (In Scope / Out of Scope)\n"
            "- Test Strategy (approach, levels, types)\n"
            "- Test Types to Execute (Functional, Regression, API, UI, Performance, Security, etc.)\n"
            "- Test Environment Requirements\n"
            "- Test Data Requirements\n"
            "- Resource Plan\n"
            "- Effort Estimation (three-point estimation)\n"
            "- Test Schedule\n"
            "- Risk Assessment with mitigation strategies\n"
            "- Entry & Exit Criteria\n"
            "- Deliverables\n"
            "- Automation Feasibility Assessment\n"
            "- Prioritized Testing Backlog\n"
            "- Requirements Traceability Matrix"
        ),
        expected_output=(
            "## Test Plan: [Project Name]\n\n"
            "### 1. Overview\n### 2. Scope\n### 3. Test Strategy\n### 4. Test Types\n"
            "### 5. Entry & Exit Criteria\n### 6. Test Environment\n### 7. Test Data\n"
            "### 8. Risk Analysis\n### 9. Effort Estimation\n### 10. Schedule\n"
            "### 11. Coverage Matrix\n### 12. Deliverables\n"
            "### Test Strategy Document with detailed approach"
        ),
        agent=agent,
        output_file="output/Planning Agent/test_plan.md",
    )
