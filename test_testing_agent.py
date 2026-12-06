
"""Test the first four agents working together."""

from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent


def main():
    project_idea = """
    Develop an online library management system.
    Students should be able to search and borrow books.
    Librarians should manage books and track returns.
    """

    # Agent 1: Requirements Analyst
    print("=" * 60)
    print("AGENT 1: REQUIREMENTS ANALYST")
    print("=" * 60)

    requirements_agent = RequirementsAgent()
    srs = requirements_agent.analyze_requirements(project_idea)
    print("\nSRS generated successfully!")

    # Agent 2: Software Architect
    print("\n" + "=" * 60)
    print("AGENT 2: SOFTWARE ARCHITECT")
    print("=" * 60)

    architect_agent = ArchitectAgent()
    architecture = architect_agent.design_architecture(srs)
    print("\nArchitecture generated successfully!")

    # Agent 3: Developer
    print("\n" + "=" * 60)
    print("AGENT 3: DEVELOPER")
    print("=" * 60)

    developer_agent = DeveloperAgent()
    implementation = developer_agent.generate_implementation(
        srs,
        architecture
    )
    print("\nImplementation generated successfully!")

    # Agent 4: Testing Agent
    print("\n" + "=" * 60)
    print("AGENT 4: TESTING AGENT")
    print("=" * 60)

    testing_agent = TestingAgent()
    testing_report = testing_agent.review_implementation(
        srs,
        architecture,
        implementation
    )

    print("\nGENERATED SOFTWARE TESTING REPORT\n")
    print(testing_report)


if __name__ == "__main__":
    main()
