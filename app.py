
"""Agentic Software Factory - Integrated Streamlit Dashboard."""

import re
import streamlit as st

from core.orchestrator import SoftwareFactoryOrchestrator
from core.code_extractor import extract_files
from core.project_writer import ProjectWriter
from agents.testing_agent import TestingAgent


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Agentic Software Factory",
    page_icon="🤖",
    layout="wide",
)

AGENTS = [
    "Requirements Analyst",
    "Software Architect",
    "Developer",
    "Testing Agent",
    "Debugging Agent",
    "Documentation Agent",
]

ARTIFACTS = {
    "SRS": "srs",
    "Architecture": "architecture",
    "Implementation": "implementation",
    "Testing Report": "testing_report",
    "Debugging Report": "debugging_report",
    "Documentation": "documentation",
}


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------

def generate_project_folder_name(project_idea):
    """Generate a readable folder name from the project idea."""

    words = re.findall(r"[A-Za-z0-9]+", project_idea)

    if not words:
        return "GeneratedProject"

    return "".join(
        word.capitalize()
        for word in words[:5]
    )


# ---------------------------------------------------------
# DASHBOARD HEADER
# ---------------------------------------------------------

st.title("🤖 Agentic Software Factory")

st.caption(
    "AI-powered multi-agent software development ecosystem"
)

st.markdown(
    "Transform a software idea into requirements, architecture, "
    "source code, testing analysis, debugging recommendations "
    "and documentation."
)

st.divider()


# ---------------------------------------------------------
# PROJECT INPUT AND WORKFLOW EXECUTION
# ---------------------------------------------------------

st.subheader("🚀 Start a New Project")

project_idea = st.text_area(
    "Describe your software project idea:",
    height=180,
    placeholder="Describe the software you want to build...",
    key="project_idea_input",
)

start_button = st.button(
    "🚀 Generate Software Project",
    type="primary",
    use_container_width=True,
)

if start_button:

    if not project_idea.strip():

        st.warning(
            "Please enter a valid software project idea before starting."
        )

    else:

        # Clear all previous project results.
        st.session_state.pop("factory_result", None)
        st.session_state.pop("extracted_files", None)
        st.session_state.pop("files_written", None)
        st.session_state.pop("project_approved", None)
        st.session_state.pop("automated_test_results", None)
        st.session_state.pop("selected_source_file", None)
        st.session_state.pop("generated_project_folder_name", None)

        progress_bar = st.progress(0)
        status_display = st.empty()
        activity_display = st.empty()

        activity_log = []
        completed_agents = set()

        st.subheader("⚙️ Agent Activity Monitor")

        def update_agent_status(agent_name, status, message):

            activity_log.append(
                f"{status.upper()} | {agent_name} | {message}"
            )

            if status == "completed":
                completed_agents.add(agent_name)

            progress_bar.progress(
                len(completed_agents) / len(AGENTS)
            )

            status_display.info(
                f"Currently processing: {agent_name} — {message}"
            )

            activity_display.code(
                "\n".join(activity_log),
                language="text",
            )

        try:

            with st.spinner(
                "AI agents are collaborating. Please wait..."
            ):

                orchestrator = SoftwareFactoryOrchestrator()

                result = orchestrator.run_workflow(
                    project_idea,
                    status_callback=update_agent_status,
                )

            st.session_state["factory_result"] = result

            if result.get("status") == "completed":

                implementation = result.get(
                    "artifacts", {}
                ).get("implementation", "")

                extracted_files = extract_files(
                    implementation
                )

                st.session_state["extracted_files"] = extracted_files

                st.session_state["files_written"] = None
                st.session_state["project_approved"] = False
                st.session_state["automated_test_results"] = None

                progress_bar.progress(1.0)

                status_display.success(
                    "All six agents completed successfully!"
                )

                st.success(
                    "Software development workflow completed!"
                )

                if extracted_files:

                    st.success(
                        f"{len(extracted_files)} source files extracted."
                    )

                else:

                    st.warning(
                        "The workflow completed, but no source files "
                        "could be extracted from the Developer Agent's "
                        "response. Review the Implementation artifact."
                    )

            else:

                status_display.error("Workflow failed.")

                st.error(
                    result.get(
                        "error",
                        "An unexpected error occurred."
                    )
                )

        except Exception as error:

            st.error(
                f"Dashboard error: {error}"
            )


# ---------------------------------------------------------
# DISPLAY WORKFLOW RESULTS
# ---------------------------------------------------------

if "factory_result" in st.session_state:

    result = st.session_state["factory_result"]

    st.divider()

    st.subheader("📊 Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Workflow Status",
        result.get("status", "unknown").upper(),
    )

    completed_count = sum(
        1
        for item in result.get("execution_history", [])
        if item.get("status") == "completed"
    )

    col2.metric(
        "Agents Completed",
        completed_count,
    )

    col3.metric(
        "Generated Artifacts",
        len(result.get("artifacts", {})),
    )

    if result.get("status") == "completed":

        st.success(
            f"Artifacts saved in: "
            f"{result.get('run_folder', 'artifacts')}"
        )

        # -------------------------------------------------
        # SOURCE CODE REVIEW AND HUMAN APPROVAL
        # -------------------------------------------------

        st.divider()

        st.subheader("💻 Generated Source Code")

        extracted_files = st.session_state.get(
            "extracted_files",
            {},
        )

        st.write(
            "Review the source-code files generated by the "
            "Developer Agent before approving project creation."
        )

        st.metric(
            "Extracted Source Files",
            len(extracted_files),
        )

        if extracted_files:

            filenames = list(extracted_files.keys())

            selected_file = st.selectbox(
                "Select a file to review:",
                filenames,
                key="selected_source_file",
            )

            selected_content = extracted_files[selected_file]

            st.caption(
                f"File: {selected_file}"
            )

            st.code(
                selected_content,
                language="text",
            )

            st.divider()

            # ---------------------------------------------
            # HUMAN APPROVAL
            # ---------------------------------------------

            st.subheader("🔐 Human Approval")

            default_project_name = generate_project_folder_name(
                result.get("project_idea", "")
            )

            project_name = st.text_input(
                "Generated project folder name:",
                value=default_project_name,
                key="generated_project_folder_name",
                help=(
                    "You can edit this name before creating "
                    "the project. Use letters, numbers, "
                    "hyphens and underscores only."
                ),
            )

            approved = st.checkbox(
                "I have reviewed the generated source files "
                "and approve creating this project.",
                key="project_approved",
            )

            if st.button(
                "✅ Approve and Create Project Files",
                type="primary",
                disabled=not approved,
                use_container_width=True,
            ):

                try:

                    writer = ProjectWriter()

                    write_result = writer.write_project_files(
                        files=extracted_files,
                        project_name=project_name,
                        approved=True,
                    )

                    st.session_state["files_written"] = write_result

                    st.success(
                        "Approved project files created successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Project creation failed: {error}"
                    )

            # ---------------------------------------------
            # DISPLAY CREATED PROJECT
            # ---------------------------------------------

            write_result = st.session_state.get(
                "files_written"
            )

            if write_result:

                st.divider()

                st.subheader("📁 Generated Project")

                st.success(
                    f"Created {write_result['total_files']} actual files!"
                )

                st.write(
                    "**Project location:**",
                    write_result["project_folder"],
                )

                with st.expander("View created files"):

                    for filename in write_result["files_created"]:

                        st.write(
                            f"📄 {filename}"
                        )

                st.info(
                    "The files have been created. The generated "
                    "application still needs to be executed and tested."
                )

                # -----------------------------------------
                # AUTOMATED TESTING
                # -----------------------------------------

                st.divider()

                st.subheader("🧪 Automated Testing")

                if st.button(
                    "Run Automated Checks",
                    type="primary",
                    key="run_automated_checks",
                ):

                    with st.spinner(
                        "Running automated checks..."
                    ):

                        try:

                            tester = TestingAgent.__new__(
                                TestingAgent
                            )

                            test_result = tester.execute_tests(
                                write_result["project_folder"]
                            )

                            st.session_state[
                                "automated_test_results"
                            ] = test_result

                        except Exception as error:

                            st.error(
                                f"Testing failed: {error}"
                            )

                test_result = st.session_state.get(
                    "automated_test_results"
                )

                if test_result:

                    st.subheader(
                        "Automated Testing Results"
                    )

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Checks",
                        test_result["total_checks"],
                    )

                    col2.metric(
                        "Passed",
                        test_result["passed"],
                    )

                    col3.metric(
                        "Failed",
                        test_result["failed"],
                    )

                    if test_result["overall_status"] == "PASSED":

                        st.success(
                            "All executed syntax checks passed!"
                        )

                    else:

                        st.warning(
                            "Some checks need attention."
                        )

                    for item in test_result["results"]:

                        with st.expander(
                            f'{item["status"]} - {item["check"]}'
                        ):

                            st.write(
                                item["output"]
                                or "No additional output."
                            )

                    if any(
                        item["status"] == "NOT CONFIGURED"
                        for item in test_result["results"]
                    ):

                        st.info(
                            "No unit-test suite is configured yet. "
                            "The results above include syntax checks only."
                        )

        else:

            st.warning(
                "No source files were extracted from the implementation. "
                "Check the Developer Agent output and file format."
            )

    # -----------------------------------------------------
    # GENERATED ARTIFACTS
    # -----------------------------------------------------

    st.divider()

    st.subheader("📁 Generated Project Artifacts")

    artifact_tabs = st.tabs(
        list(ARTIFACTS.keys())
    )

    for tab, (display_name, artifact_key) in zip(
        artifact_tabs,
        ARTIFACTS.items(),
    ):

        with tab:

            content = result.get(
                "artifacts", {}
            ).get(artifact_key)

            if content:

                st.caption(
                    f"{len(content):,} characters generated"
                )

                st.download_button(
                    label=f"⬇️ Download {display_name}",
                    data=content,
                    file_name=f"{artifact_key}.md",
                    mime="text/markdown",
                    key=f"download_{artifact_key}",
                )

                st.text_area(
                    f"{display_name} Content",
                    value=content,
                    height=400,
                    disabled=True,
                    key=f"view_{artifact_key}",
                )

            else:

                st.info(
                    "This artifact was not generated."
                )

    # -----------------------------------------------------
    # EXECUTION HISTORY
    # -----------------------------------------------------

    st.divider()

    st.subheader("📜 Execution History")

    for record in result.get("execution_history", []):

        status = record.get(
            "status",
            "unknown",
        ).upper()

        message = record.get(
            "message",
            "",
        )

        agent = record.get(
            "agent",
            "Agent",
        )

        if status == "COMPLETED":

            st.success(
                f"{agent}: {status} — {message}"
            )

        elif status == "RUNNING":

            st.info(
                f"{agent}: {status} — {message}"
            )

        else:

            st.error(
                f"{agent}: {status} — {message}"
            )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "Agentic Software Factory | Python | Streamlit | Google Gemini"
)
