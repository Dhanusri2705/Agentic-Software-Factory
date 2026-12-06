
"""Reusable base class for all software factory agents."""

from core.llm import generate_response


class BaseAgent:
    """Common functionality shared by all AI agents."""

    def __init__(self, name: str, role: str, instructions: str):
        self.name = name
        self.role = role
        self.instructions = instructions

    def run(self, task: str, context: str = "") -> str:
        """Execute the agent's assigned task."""

        prompt = f"""
You are an AI agent in an Agentic Software Factory.

Agent Name: {self.name}
Agent Role: {self.role}

Instructions:
{self.instructions}

Previous Agent Context:
{context if context else "No previous context provided."}

Current Task:
{task}

Provide a clear, structured and useful response.
"""

        return generate_response(prompt)
