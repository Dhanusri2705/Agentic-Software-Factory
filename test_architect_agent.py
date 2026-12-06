"""Test the Software Architect Agent."""

from agents.architect_agent import ArchitectAgent
from agents.requirements_agent import RequirementsAgent


def main():
    # Agent 1: Generate requirements
    requirements_agent = RequirementsAgent()

    project_idea = """
    Develop an online library management system.
    Students should be able to search and borrow books.
    Librarians should manage books and track returns.
    """

    print("=" * 60)
    print("AGENT 1: REQUIREMENTS ANALYST")
    print("=" * 60)

    srs = requirements_agent.analyze_requirements(project_idea)

    print("\nSRS GENERATED SUCCESSFULLY!")

    # Agent 2: Generate architecture using Agent 1 output
    architect_agent = ArchitectAgent()

    print("\n" + "=" * 60)
    print("AGENT 2: SOFTWARE ARCHITECT")
    print("=" * 60)

    architecture = architect_agent.design_architecture(srs)

    print("\nGENERATED SYSTEM ARCHITECTURE\n")
    print(architecture)


if __name__ == "__main__":
    main()