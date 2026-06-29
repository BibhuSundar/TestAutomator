from crewai import Task
from agents.requirement_agent import create_requirement_agent

def create_requirement_task() -> Task:
    agent = create_requirement_agent()
    return Task(
        name="Extract and Structure Requirements",
        description=(
            "You are given the content of product requirement documents below."
            "Your job is to analyze them and produce a structured requirements document."
            "\n\n"
            "=== INPUT DOCUMENTS ===\n"
            "{data_content}\n"
            "=== END INPUT ===\n"
            "\n"
            "Analyze the documents and extract:\n"
            "- Business objectives\n"
            "- Epics and user stories\n"
            "- Functional requirements (with IDs like FR-01, FR-02)\n"
            "- Non-functional requirements (performance, security, accessibility, etc.)\n"
            "- Business rules\n"
            "- Validation rules\n"
            "- Acceptance criteria for each user story\n"
            "- Dependencies\n"
            "- Risks, ambiguities, and assumptions\n"
            "\n"
            "Also create a Requirement Traceability Matrix (RTM) mapping each requirement to its source."
        ),
        expected_output=(
            "## Structured Requirements Document\n\n"
            "### Business Objectives\n..."
            "### Epics & User Stories\n..."
            "### Functional Requirements\n| ID | Requirement | Priority | Source |\n"
            "### Non-Functional Requirements\n..."
            "### Business Rules\n..."
            "### Validation Rules\n..."
            "### Acceptance Criteria\n..."
            "### Risks & Assumptions\n..."
            "### Requirement Traceability Matrix\n| Req ID | Requirement | Source | Test Cases |\n"
            "### JSON Output\n```json\n{...}\n```"
        ),
        agent=agent,
        output_file="output/Requirement Agent/structured_requirements.md",
    )
