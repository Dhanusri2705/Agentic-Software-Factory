@'
# Agentic Software Factory

An AI-powered multi-agent software development ecosystem that automates the Software Development Life Cycle (SDLC), from requirements analysis and architecture design to code generation, testing, debugging, and documentation.

## Project Overview

Agentic Software Factory uses multiple specialized AI agents that collaborate to transform a user's project idea into a structured software application.

The system is powered by Google's Gemini API and provides an interactive Streamlit dashboard.

## AI Agents

1. **Requirements Agent** – Analyses project ideas and identifies functional and non-functional requirements.
2. **Architect Agent** – Designs the application architecture and technology stack.
3. **Developer Agent** – Generates application source code.
4. **Testing Agent** – Performs automated testing and identifies potential issues.
5. **Debugging Agent** – Analyses errors and suggests possible fixes.
6. **Documentation Agent** – Generates project documentation.

## Key Features

- Multi-agent collaboration across SDLC stages.
- AI-powered requirements analysis and architecture design.
- Automated source code generation.
- Generated code extraction and project file creation.
- Automated testing and debugging support.
- Documentation generation.
- Human approval workflow for controlled project execution.
- Interactive Streamlit dashboard.

## Technology Stack

- **Language:** Python
- **AI Model:** Google Gemini
- **Frontend / Dashboard:** Streamlit
- **Libraries:** See `requirements.txt`

## Project Structure

```text
AgenticSoftwareFactory/
├── agents/
│   ├── requirements_agent.py
│   ├── architect_agent.py
│   ├── developer_agent.py
│   ├── testing_agent.py
│   ├── debugging_agent.py
│   └── documentation_agent.py
├── core/
│   ├── llm.py
│   ├── orchestrator.py
│   ├── code_extractor.py
│   ├── project_writer.py
│   └── state.py
├── tests/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md# Agentic-Software-Factory
