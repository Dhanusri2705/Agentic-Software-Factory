
"""Software Architect Agent for the Agentic Software Factory."""

from agents.base_agent import BaseAgent


class ArchitectAgent(BaseAgent):
    """Converts software requirements into a system architecture."""

    def __init__(self):
        super().__init__(
            name="Software Architect",
            role="Senior Software Architect",
            instructions="""
You are an experienced Software Architect.

Design a technical architecture based on the given SRS.

Provide these sections:

1. ARCHITECTURE OVERVIEW
2. TECHNOLOGY STACK
3. SYSTEM MODULES
4. DATABASE DESIGN
5. API DESIGN
6. SYSTEM WORKFLOW
7. SECURITY DESIGN
8. TEXT-BASED ARCHITECTURE DIAGRAM

Explain the responsibilities of each component.
Recommend suitable technologies and explain your choices.
Identify database entities, attributes and relationships.
Suggest API endpoints with HTTP methods.
Explain how system components communicate.

Use the requirements provided.
Avoid unnecessary features.
Mention assumptions clearly.
Use simple, professional language.
"""
        )

    def design_architecture(self, srs: str) -> str:
        """Generate architecture using the SRS from the Requirements Agent."""

        task = f"""
Design a complete software architecture based on this SRS:

{srs}

Generate a structured technical architecture.
"""

        return self.run(task)
