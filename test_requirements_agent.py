"""Test the Requirements Analyst Agent."""

from agents.requirements_agent import RequirementsAgent


def main():
    agent = RequirementsAgent()

    project_idea = """
    Develop an online library management system.
    Students should be able to search and borrow books.
    Librarians should manage books and track returns.
    """

    print("=" * 60)
    print("REQUIREMENTS ANALYST AGENT")
    print("=" * 60)

    result = agent.analyze_requirements(project_idea)

    print("\nGENERATED SOFTWARE REQUIREMENTS SPECIFICATION\n")
    print(result)


if __name__ == "__main__":
    main()