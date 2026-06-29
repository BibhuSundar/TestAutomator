from crewai import Task
from agents.designer_agent import create_designer_agent

def create_designer_task() -> Task:
    agent = create_designer_agent()
    return Task(
        name="Design Test Scenarios and Test Cases",
        description=(
            "Review the approved requirements and test plan. Generate comprehensive "
            "test scenarios and detailed test cases."
            "\n\n"
            "Generate:\n"
            "- End-to-end test scenarios for each feature/epic\n"
            "- Detailed manual test cases with clear execution steps\n"
            "- Positive, negative, boundary, and edge-case test cases\n"
            "- API test cases (request/response validation)\n"
            "- UI test cases\n"
            "- Integration test cases\n"
            "- Smoke, sanity, and regression test suites\n"
            "- Map each test case to its requirement (RTM)\n"
            "- Assign priorities and risk levels\n"
            "- Recommend automation candidates"
        ),
        expected_output=(
            "## Test Design Document\n\n"
            "### Test Scenarios\n| ID | Scenario | Priority |\n"
            "### Manual Test Cases\n| TC ID | Title | Steps | Expected Result | Priority | Requirement |\n"
            "### API Test Cases\n| TC ID | Endpoint | Method | Request | Expected Response |\n"
            "### UI Test Cases\n| TC ID | Page | Element | Action | Expected |\n"
            "### Test Suites\n- Smoke Suite\n- Sanity Suite\n- Regression Suite\n"
            "### Automation Candidate List\n"
            "### Updated RTM\n"
            "### Test Coverage Report"
        ),
        agent=agent,
        output_file="output/Designer Agent/test_cases.md",
    )
