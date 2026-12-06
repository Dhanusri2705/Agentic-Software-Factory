
"""Test all six specialized agents working together."""

from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent
from agents.documentation_agent import DocumentationAgent


def main():
    project_idea = """
    Develop an online library management system.
    Students should be able to search and borrow books.
    Librarians should manage books and track returns.
    """

    # Agent 1
    print("=" * 60)
    print("AGENT 1: REQUIREMENTS ANALYST")
    print("=" * 60)

    requirements_agent = RequirementsAgent()
    srs = requirements_agent.analyze_requirements(project_idea)
    print("\nSRS generated successfully!")

    # Agent 2
    print("\n" + "=" * 60)
    print("AGENT 2: SOFTWARE ARCHITECT")
    print("=" * 60)

    architect_agent = ArchitectAgent()
    architecture = architect_agent.design_architecture(srs)
    print("\nArchitecture generated successfully!")

    # Agent 3
    print("\n" + "=" * 60)
    print("AGENT 3: DEVELOPER")
    print("=" * 60)

    developer_agent = DeveloperAgent()
    implementation = developer_agent.generate_implementation(
        srs,
        architecture
    )
    print("\nImplementation generated successfully!")

    # Agent 4
    print("\n" + "=" * 60)
    print("AGENT 4: TESTING AGENT")
    print("=" * 60)

    testing_agent = TestingAgent()
    testing_report = testing_agent.review_implementation(
        srs,
        architecture,
        implementation
    )
    print("\nTesting report generated successfully!")

    # Agent 5
    print("\n" + "=" * 60)
    print("AGENT 5: DEBUGGING AGENT")
    print("=" * 60)

    debugging_agent = DebuggingAgent()
    debugging_report = debugging_agent.debug_implementation(
        srs,
        implementation,
        testing_report
    )
    print("\nDebugging report generated successfully!")

    # Agent 6
    print("\n" + "=" * 60)
    print("AGENT 6: DOCUMENTATION AGENT")
    print("=" * 60)

    documentation_agent = DocumentationAgent()

    documentation = documentation_agent.generate_documentation(
        project_idea,
        srs,
        architecture,
        implementation,
        testing_report,
        debugging_report
    )

    print("\nGENERATED PROJECT DOCUMENTATION\n")
    print(documentation)


if __name__ == "__main__":
    main()
