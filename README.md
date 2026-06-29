# TestAutomator

A multi-agent system that orchestrates the complete Software Testing Life Cycle (STLC) using **CrewAI**. It autonomously converts product requirement documents (PRDs, BRDs, SRS, user stories) into structured requirements, test plans, test cases, automation scripts, code reviews, execution results, and final release readiness reports.

## Architecture

TestAutomator uses 7 specialized AI agents in a sequential pipeline:

```
Requirement Agent
      │
      ▼
  Planning Agent
      │
      ▼
  Designer Agent
      │
      ▼
  Automator Agent
      │
      ▼
  Code Review Agent
      │
      ▼
  Test Lab Agent
      │
      ▼
  Test Report Agent
```

Each agent's output feeds directly into the next, creating a fully automated STLC workflow.

## Sub-Agents

| # | Agent | Input | Output |
|---|-------|-------|--------|
| 1 | **Requirement Agent** | PRD/BRD/SRS/user story files from `data/` | Structured requirements, RTM, JSON output |
| 2 | **Planning Agent** | Structured requirements + RTM | Test plan, strategy, scope, risk assessment, schedule |
| 3 | **Designer Agent** | Test plan + requirements | Test scenarios, manual/API/UI test cases, automation candidates |
| 4 | **Automator Agent** | Approved test cases + automation candidates | Playwright/POM scripts, API tests, config files, test suites |
| 5 | **Code Review Agent** | Automation scripts | Code review report, quality score, pass/fail decision |
| 6 | **Test Lab Agent** | Approved scripts + test cases | Execution results, logs, failure classification, defect candidates |
| 7 | **Test Report Agent** | Execution results | Test summary, quality metrics, Go/No-Go recommendation |

## Prerequisites

- Python 3.11+
- Ollama installed (for local LLM) or OpenAI API key

## Quick Start

```bash
# 1. Clone and enter the project
git clone <repo-url> TestAutomator
cd TestAutomator

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure LLM (edit .env)
# For Ollama (recommended - free):
#   OPENAI_API_BASE=http://localhost:11434/v1
#   OPENAI_MODEL_NAME=llama3.2
#   OPENAI_API_KEY=ollama
#
# For OpenAI:
#   OPENAI_API_KEY=sk-...
#   OPENAI_MODEL_NAME=gpt-4o

# 4. Place your requirement documents in data/
#    Supported: PDF, DOCX, XLSX, TXT, MD

# 5. Run the pipeline
python src/main.py
```

## Project Structure

```
TestAutomator/
├── .env                          # Configuration (API keys, model, paths)
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── Sub-AgentSpec/                # Full specifications for all 7 agents
│   ├── RequirementAgent.md
│   ├── PlanningAgent.md
│   ├── DesignerAgent.md
│   ├── AutomatorAgent.md
│   ├── CodeReviewAgent.md
│   ├── TestExecutionAgent.md
│   ├── TestReportAgent.md
│   └── TestAutomatorCrew.md
├── Skills/                       # CrewAI skill files (agent knowledge)
│   └── all/
│       ├── playwright-e2e-testing/SKILL.md
│       ├── test-plan-generation/SKILL.md
│       └── code-review-excellence/SKILL.md
├── data/                         # [INPUT] Place PRD/BRD/user story files here
├── context/                      # [OPTIONAL] Context files per agent
├── output/                       # [OUTPUT] Generated artifacts
│   ├── Requirement Agent/
│   ├── Planning Agent/
│   ├── Designer Agent/
│   ├── Automator Agent/
│   ├── Code Review Agent/
│   ├── Test Lab Agent/
│   └── Test Report Agent/
├── agents/                       # Agent definitions (role, goal, backstory)
├── tasks/                        # Task definitions (description, expected output)
├── tools/                        # Custom CrewAI tools
└── src/
    ├── orchestrator.py           # Crew orchestration & pipeline runner
    └── main.py                   # Entry point
```

## Configuration

Edit `.env` to configure:

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | API key (or `ollama` for local) | `ollama` |
| `OPENAI_API_BASE` | API base URL | `http://localhost:11434/v1` |
| `OPENAI_MODEL_NAME` | LLM model | `llama3.2` |
| `INPUT_DATA_DIR` | Input documents folder | `data` |
| `OUTPUT_DIR` | Output artifacts folder | `output` |
| `SKILLS_DIR` | Skill files folder | `Skills` |
| `CONTEXT_DIR` | Context files folder | `context` |

### Running with Ollama (Local, Free)

```bash
# Install Ollama from https://ollama.com
ollama pull llama3.2
```

Then set `.env`:
```env
OPENAI_API_BASE=http://localhost:11434/v1
OPENAI_MODEL_NAME=llama3.2
OPENAI_API_KEY=ollama
```

### Running with OpenAI

```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL_NAME=gpt-4o
```

## Customization

- **Skill files**: Add `.SKILL.md` files in `Skills/all/<skill-name>/SKILL.md` to guide agent behavior. The `name` in frontmatter must match the directory name (lowercase kebab-case).
- **Agent behavior**: Modify agent role, goal, and backstory in `agents/<agent_name>.py`
- **Task scope**: Adjust task descriptions and expected outputs in `tasks/<agent_name>.py`
- **Input data**: Place any combination of PDF, DOCX, XLSX, TXT, or MD files in `data/`

## Input File Support

| Format | Library | Notes |
|--------|---------|-------|
| PDF | `pdfplumber` | Text extraction from PDFs |
| DOCX | `python-docx` | Word documents |
| XLSX | `openpyxl` | Excel spreadsheets |
| TXT/MD | Built-in | Plain text and markdown |

## License

MIT
