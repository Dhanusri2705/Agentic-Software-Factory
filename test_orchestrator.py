
"""Test the Central Orchestrator."""

from core.orchestrator import SoftwareFactoryOrchestrator


def main():
    project_idea = """
    Develop an online library management system.

    Students should be able to:
    - Register and log in.
    - Search for books.
    - Request books for borrowing.
    - View their borrowing history.

    Librarians should be able to:
    - Manage the book catalog.
    - Approve or reject borrowing requests.
    - Track book returns.
    """

    print("=" * 65)
    print("       AGENTIC SOFTWARE FACTORY")
    print("       CENTRAL ORCHESTRATOR TEST")
    print("=" * 65)

    orchestrator = SoftwareFactoryOrchestrator()

    result = orchestrator.run_workflow(project_idea)

    print("\n" + "=" * 65)
    print("WORKFLOW SUMMARY")
    print("=" * 65)

    print("Project Status:", result["status"])

    print("\nAgent Execution History:")

    for record in result["execution_history"]:
        print(
            f'{record["agent"]}: {record["status"]}'
        )

    print("\nGenerated Artifacts:")

    for name, content in result["artifacts"].items():
        print(f"- {name}: Generated ({len(content)} characters)")

    if result["status"] == "completed":
        print("\nAll six agents completed successfully!")
        print("Artifact Folder:", result["run_folder"])
    else:
        print("\nWorkflow encountered an error:")
        print(result.get("error", "Unknown error"))


if __name__ == "__main__":
    main()
