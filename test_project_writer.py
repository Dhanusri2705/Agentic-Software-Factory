
"""Test the human-approved project writer."""

from core.project_writer import ProjectWriter


def main():
    writer = ProjectWriter()

    # Small sample project for testing.
    sample_files = {
        "backend/server.js": (
            "console.log('Backend server started');\n"
        ),
        "frontend/src/App.jsx": (
            "function App() {\n"
            "    return <h1>Hello Library</h1>;\n"
            "}\n\n"
            "export default App;\n"
        ),
        "README.md": "# Sample Generated Project\n",
    }

    print("=" * 60)
    print("PROJECT WRITER TEST")
    print("=" * 60)

    # First, verify that writing without approval is blocked.
    try:
        writer.write_project_files(
            sample_files,
            "WriterTestProject",
            approved=False,
        )
    except PermissionError as error:
        print("\n[PASS] Unapproved writing was blocked.")
        print(error)

    # Now write after explicit test approval.
    print("\nTesting approved file creation...")

    try:
        result = writer.write_project_files(
            sample_files,
            "WriterTestProject",
            approved=True,
        )

        print("\n[PASS] Project created successfully!")
        print("Project folder:", result["project_folder"])
        print("Files created:", result["total_files"])

        for filename in result["files_created"]:
            print("-", filename)

    except Exception as error:
        print("\n[FAILED]", error)


if __name__ == "__main__":
    main()
