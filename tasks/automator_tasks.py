from crewai import Task
from agents.automator_agent import create_automator_agent

def create_automator_task() -> Task:
    agent = create_automator_agent()
    return Task(
        name="Generate Automation Scripts",
        description=(
            "Review the approved test cases and automation candidates. Generate "
            "high-quality automation scripts following best practices."
            "\n\n"
            "Generate:\n"
            "- Page Object Model classes (base page + concrete page objects)\n"
            "- Playwright test scripts with resilient selectors (getByRole, getByLabel)\n"
            "- API test classes\n"
            "- Utility/helper classes\n"
            "- Test data files\n"
            "- Configuration files (playwright.config.ts)\n"
            "- Organize into test suites with tags (smoke, regression, sanity)\n"
            "- Use proper assertions, auto-waiting, and CI/CD patterns"
        ),
        expected_output=(
            "## Automation Scripts\n\n"
            "### Project Structure\n```\ntests/\n  e2e/\n  pages/\n  fixtures/\n  utils/\n```\n"
            "### Base Page Class\n```typescript\n...\n```\n"
            "### Page Object Classes\n```typescript\n...\n```\n"
            "### Test Scripts\n```typescript\n...\n```\n"
            "### API Test Classes\n```typescript\n...\n```\n"
            "### Configuration\n```typescript\n...\n```\n"
            "### Test Suites with Execution Tags\n"
            "### Automation Coverage Report"
        ),
        agent=agent,
        output_file="output/Automator Agent/automation_scripts.md",
    )
