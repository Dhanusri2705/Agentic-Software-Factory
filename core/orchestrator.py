
"""Central Orchestrator for the Agentic Software Factory."""

import json
from datetime import datetime
from pathlib import Path

from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent
from agents.documentation_agent import DocumentationAgent


class SoftwareFactoryOrchestrator:
    """Coordinates all specialized agents in the software development workflow."""

    def __init__(self):
        self.project_root = Path(__file__).resolve().parent.parent
        self.artifacts_root = self.project_root / "artifacts"

        self.artifacts_root.mkdir(parents=True, exist_ok=True)

        self.agents = {
            "Requirements Analyst": RequirementsAgent(),
            "Software Architect": ArchitectAgent(),
            "Developer": DeveloperAgent(),
            "Testing Agent": TestingAgent(),
            "Debugging Agent": DebuggingAgent(),
            "Documentation Agent": DocumentationAgent(),
        }

        self.execution_history = []

        self.project_state = {
            "project_idea": "",
            "status": "not_started",
            "artifacts": {},
            "execution_history": [],
        }

    def _save_artifact(self, run_folder, filename, content):
        """Save an agent's output as a text artifact."""

        file_path = run_folder / filename
        file_path.write_text(content, encoding="utf-8")

        return str(file_path.relative_to(self.project_root))

    def _record_execution(self, agent_name, status, message=""):
        """Record the execution status of an agent."""

        record = {
            "agent": agent_name,
            "status": status,
            "message": message,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }

        self.execution_history.append(record)
        self.project_state["execution_history"] = self.execution_history.copy()

    def _save_history(self):
        """Save the workflow execution history."""

        history_path = self.artifacts_root / "execution_history.json"

        history_path.write_text(
            json.dumps(
                self.execution_history,
                indent=4
            ),
            encoding="utf-8"
        )

    def run_workflow(self, project_idea, status_callback=None):
        """Execute all six agents in the correct SDLC order."""

        if not project_idea or not project_idea.strip():
            raise ValueError("Please provide a valid software project idea.")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_folder = self.artifacts_root / f"run_{timestamp}"
        run_folder.mkdir(parents=True, exist_ok=True)

        self.execution_history = []

        self.project_state = {
            "project_idea": project_idea,
            "status": "running",
            "artifacts": {},
            "execution_history": [],
        }

        def update_status(agent_name, status, message=""):
            self._record_execution(agent_name, status, message)
            self._save_history()

            if status_callback:
                status_callback(agent_name, status, message)

            print(f"[{status.upper()}] {agent_name}: {message}")

        try:
            # Agent 1: Requirements Analyst
            update_status("Requirements Analyst", "running", "Analyzing project idea")

            srs = self.agents["Requirements Analyst"].analyze_requirements(
                project_idea
            )

            self.project_state["artifacts"]["srs"] = srs
            self._save_artifact(run_folder, "01_requirements.md", srs)

            update_status("Requirements Analyst", "completed", "SRS generated")

            # Agent 2: Software Architect
            update_status("Software Architect", "running", "Designing system architecture")

            architecture = self.agents["Software Architect"].design_architecture(
                srs
            )

            self.project_state["artifacts"]["architecture"] = architecture
            self._save_artifact(run_folder, "02_architecture.md", architecture)

            update_status("Software Architect", "completed", "Architecture generated")

            # Agent 3: Developer
            update_status("Developer", "running", "Generating implementation")

            implementation = self.agents["Developer"].generate_implementation(
                srs,
                architecture
            )

            self.project_state["artifacts"]["implementation"] = implementation
            self._save_artifact(run_folder, "03_implementation.md", implementation)

            update_status("Developer", "completed", "Implementation generated")

            # Agent 4: Testing Agent
            update_status("Testing Agent", "running", "Reviewing implementation")

            testing_report = self.agents["Testing Agent"].review_implementation(
                srs,
                architecture,
                implementation
            )

            self.project_state["artifacts"]["testing_report"] = testing_report
            self._save_artifact(run_folder, "04_testing_report.md", testing_report)

            update_status("Testing Agent", "completed", "Testing report generated")

            # Agent 5: Debugging Agent
            update_status("Debugging Agent", "running", "Analyzing potential defects")

            debugging_report = self.agents["Debugging Agent"].debug_implementation(
                srs,
                implementation,
                testing_report
            )

            self.project_state["artifacts"]["debugging_report"] = debugging_report
            self._save_artifact(run_folder, "05_debugging_report.md", debugging_report)

            update_status("Debugging Agent", "completed", "Debugging report generated")

            # Agent 6: Documentation Agent
            update_status("Documentation Agent", "running", "Preparing project documentation")

            documentation = self.agents["Documentation Agent"].generate_documentation(
                project_idea,
                srs,
                architecture,
                implementation,
                testing_report,
                debugging_report
            )

            self.project_state["artifacts"]["documentation"] = documentation
            self._save_artifact(run_folder, "06_documentation.md", documentation)

            update_status("Documentation Agent", "completed", "Documentation generated")

            self.project_state["status"] = "completed"
            self.project_state["run_folder"] = str(
                run_folder.relative_to(self.project_root)
            )

            self._save_history()

            print("\nSOFTWARE FACTORY WORKFLOW COMPLETED SUCCESSFULLY!")

            return self.project_state

        except Exception as error:
            self.project_state["status"] = "failed"
            self.project_state["error"] = str(error)

            self._record_execution(
                "Workflow",
                "failed",
                str(error)
            )

            self._save_history()

            print(f"\nWORKFLOW FAILED: {error}")

            return self.project_state
