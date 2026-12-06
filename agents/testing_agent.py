
"""Testing Agent for the Agentic Software Factory."""

import json
import subprocess
from pathlib import Path

from agents.base_agent import BaseAgent


class TestingAgent(BaseAgent):
    """Reviews implementations and executes available automated checks."""

    def __init__(self):
        super().__init__(
            name="Testing Agent",
            role="Software Test Engineer",
            instructions="""
You are an experienced Software Test Engineer.

Review the implementation and prepare a structured testing report.

Include:
1. Implementation review
2. Testing objectives and scope
3. Positive and negative test cases
4. Requirements coverage
5. Potential defects and severity
6. Testing recommendations

IMPORTANT:
- Do not invent test execution results.
- Distinguish potential defects from confirmed defects.
- Use clear professional language.
"""
        )

    def review_implementation(
        self,
        srs: str,
        architecture: str,
        implementation: str
    ) -> str:
        """Generate an AI-based software testing report."""

        task = f"""
Review the following software project.

SOFTWARE REQUIREMENTS SPECIFICATION:
{srs}

SYSTEM ARCHITECTURE:
{architecture}

GENERATED IMPLEMENTATION:
{implementation}

Prepare a complete software testing report.
Include test cases, expected results, requirements coverage
and potential defects.
"""

        context = """
The Requirements Analyst generated the SRS.
The Software Architect generated the architecture.
The Developer Agent generated the implementation.
"""

        return self.run(task, context)

    def execute_tests(self, project_folder, timeout=60):
        """
        Execute available automated checks in an approved project.

        Supported:
        - JavaScript syntax validation using Node.js.
        - Configured npm test scripts.

        Does not install dependencies or execute application startup scripts.
        """

        project_path = Path(project_folder).resolve()

        if not project_path.is_dir():
            raise ValueError("Generated project folder does not exist.")

        results = []

        def run_command(name, command, working_directory):
            try:
                completed = subprocess.run(
                    command,
                    cwd=working_directory,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    shell=False,
                )

                results.append({
                    "check": name,
                    "status": (
                        "PASSED" if completed.returncode == 0 else "FAILED"
                    ),
                    "return_code": completed.returncode,
                    "output": (
                        completed.stdout + "\n" + completed.stderr
                    ).strip()[-10000:],
                })

            except subprocess.TimeoutExpired:
                results.append({
                    "check": name,
                    "status": "TIMEOUT",
                    "return_code": None,
                    "output": f"Check exceeded {timeout} seconds.",
                })

            except FileNotFoundError:
                results.append({
                    "check": name,
                    "status": "NOT AVAILABLE",
                    "return_code": None,
                    "output": "Required executable was not found.",
                })

            except Exception as error:
                results.append({
                    "check": name,
                    "status": "ERROR",
                    "return_code": None,
                    "output": str(error),
                })

        # Check JavaScript source syntax.
        js_files = [
            path for path in project_path.rglob("*.js")
            if not any(
                part in {"node_modules", ".git"}
                for part in path.parts
            )
        ]

        for js_file in js_files:
            run_command(
                f"JavaScript syntax: {js_file.relative_to(project_path)}",
                ["node", "--check", str(js_file)],
                project_path,
            )

        # Detect and execute explicitly configured npm test scripts.
        package_files = [
            path for path in project_path.rglob("package.json")
            if not any(
                part in {"node_modules", ".git"}
                for part in path.parts
            )
        ]

        test_script_found = False

        for package_file in package_files:
            try:
                package_data = json.loads(
                    package_file.read_text(encoding="utf-8")
                )

                test_script = package_data.get(
                    "scripts", {}
                ).get("test")

                if test_script:
                    test_script_found = True

                    run_command(
                        f"npm test: {package_file.parent.relative_to(project_path)}",
                        ["npm.cmd", "test"],
                        package_file.parent,
                    )

            except (OSError, json.JSONDecodeError) as error:
                results.append({
                    "check": f"Package configuration: {package_file}",
                    "status": "ERROR",
                    "return_code": None,
                    "output": str(error),
                })

        if not test_script_found:
            results.append({
                "check": "Automated test suite detection",
                "status": "NOT CONFIGURED",
                "return_code": None,
                "output": "No npm test script was found. No unit tests were executed.",
            })

        passed = sum(
            result["status"] == "PASSED" for result in results
        )

        failed = sum(
            result["status"] == "FAILED" for result in results
        )

        return {
            "project_folder": str(project_path),
            "total_checks": len(results),
            "passed": passed,
            "failed": failed,
            "results": results,
            "overall_status": (
                "FAILED" if failed else
                "PASSED" if passed and all(
                    item["status"] in {"PASSED", "NOT CONFIGURED"}
                    for item in results
                ) else
                "NO CHECKS COMPLETED"
            ),
        }
