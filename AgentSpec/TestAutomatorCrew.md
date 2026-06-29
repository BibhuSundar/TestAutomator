Act as an AI Expert with 15+ years of experience. Build a multi-agent system called "TestAutomator".

TestAutomator will act as the Orchestrator Agent and manage the following sub-agents:

1. Requirement Agent
2. Planning Agent
3. Designer Agent
4. Automator Agent
5. Code Review Agent
6. Test Execution Agent
7. Test Report Agent

Before implementing each sub-agent, ask for its goal, objective, business context, skills, rules, or reference files. I will provide the required information for each agent.

Ensure all sub-agents are implemented according to the provided requirements and context.

After building all sub-agents, orchestrate them using the Test Automator Agent. You should use CrewAI only.



Important:
- Do not make assumptions regarding each and every sub agent and orchestrator agent behavior, or workflows.
- Do not make assumptions regarding goal, objective, business context, skills, rules, or reference files for each and every sub agent.
- Ask for clarification whenever requirements are unclear.
- Confirm architecture, Agent technology stack, and agent responsibilities before implementation.
- Make sure each and every sub agent should be work like plug in play product where user only give details in .env file and data folder to get output.
- All library installation name should be store in requirement.txt file
- All the skill file and context file should be store in side context  and Skill - - Folder structure should be Skill->Agent Name -> Skill.md file, Same applicable for context and data folder. also for sub-agents.
- Make sure not creating any frontend UI.
- Create README.MD file


Workflow Diagram :

Requirements Analysis Agent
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
    Test Execution Agent
            │
     ┌──────┼─────────────┐
     ▼      ▼             ▼
Execution  Evidence     Failure
Results   Collection  Classification
     └──────┼─────────────┘
            ▼
Reporting & Test Closure Agent