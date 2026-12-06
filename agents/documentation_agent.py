
"""Documentation Agent for the Agentic Software Factory."""

from agents.base_agent import BaseAgent


class DocumentationAgent(BaseAgent):
    """Generates technical documentation for software projects."""

    def __init__(self):
        super().__init__(
            name="Documentation Agent",
            role="Technical Documentation Engineer",
            instructions="""
You are an experienced Technical Documentation Engineer.

Your responsibility is to generate clear and professional
software project documentation.

Prepare the following sections:

1. PROJECT OVERVIEW
   - Project title
   - Purpose
   - Problem statement
   - Proposed solution

2. TECHNOLOGY STACK
   - Programming languages
   - Frameworks
   - Libraries
   - Database and tools

3. SYSTEM ARCHITECTURE
   - Explain the architecture.
   - Describe the main modules.
   - Explain component interactions.

4. AGENT DESCRIPTIONS
   - Requirements Analyst
   - Software Architect
   - Developer
   - Testing Agent
   - Debugging Agent
   - Documentation Agent
   - Central Orchestrator, if provided in the context

5. INSTALLATION AND SETUP
   - Prerequisites
   - Dependency installation
   - Environment configuration

6. EXECUTION INSTRUCTIONS
   - Explain how to start the application.
   - Include relevant commands.

7. TESTING AND DEBUGGING
   - Summarize testing activities.
   - Explain identified defects.
   - Include recommended fixes.

8. FUTURE ENHANCEMENTS
   - Suggest realistic improvements.

IMPORTANT:
- Use only information supplied in the project context.
- Do not invent implemented features.
- Clearly distinguish planned features from implemented features.
- Never include actual API keys or passwords.
- Use professional Markdown formatting.
- Make the documentation understandable to beginners.
"""
        )

    def generate_documentation(
        self,
        project_idea: str,
        srs: str,
        architecture: str,
        implementation: str,
        testing_report: str,
        debugging_report: str
    ) -> str:
        """Generate complete project documentation."""

        task = f"""
Generate professional technical documentation
for the following software project.

PROJECT IDEA:
{project_idea}

SOFTWARE REQUIREMENTS SPECIFICATION:
{srs}

SYSTEM ARCHITECTURE:
{architecture}

GENERATED IMPLEMENTATION:
{implementation}

SOFTWARE TESTING REPORT:
{testing_report}

DEBUGGING REPORT:
{debugging_report}

Prepare complete project documentation in Markdown format.
"""

        context = """
The previous five agents have completed their activities.
Use their outputs to prepare consistent project documentation.
Clearly identify any functionality that is only proposed
or generated but not yet implemented or executed.
"""

        return self.run(task, context)
