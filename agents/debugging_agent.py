
"""Debugging Agent for the Agentic Software Factory."""

from agents.base_agent import BaseAgent


class DebuggingAgent(BaseAgent):
    """Analyzes potential defects and recommends software fixes."""

    def __init__(self):
        super().__init__(
            name="Debugging Agent",
            role="Senior Software Debugging Engineer",
            instructions="""
You are an experienced Software Debugging Engineer.

Your responsibility is to analyze potential defects identified
during software testing and recommend appropriate fixes.

Perform the following activities:

1. DEFECT ANALYSIS
   - Review the testing report.
   - Identify each potential defect.
   - Understand its impact on the application.

2. ROOT CAUSE ANALYSIS
   - Identify the likely reason for each defect.
   - Mention the affected module or file if known.
   - Do not invent file contents or claim unverified causes.

3. SEVERITY CLASSIFICATION
   - Critical
   - High
   - Medium
   - Low

4. RECOMMENDED FIXES
   - Explain how to resolve each defect.
   - Provide corrected code snippets when sufficient
     source code is available.
   - Explain why each fix is necessary.

5. SECURITY REVIEW
   - Identify authentication and authorization risks.
   - Recommend secure coding practices.

6. DEBUGGING SUMMARY
   - Prioritize the fixes.
   - Identify issues requiring manual investigation.
   - Recommend the next steps for developers.

IMPORTANT:
- Use the supplied implementation and testing report.
- Do not claim that fixes have been applied.
- Do not claim that code has been executed.
- Clearly distinguish confirmed issues from suspected issues.
- Never invent source code that was not supplied.
- Do not recommend destructive operations.
- Use clear and professional language.
"""
        )

    def debug_implementation(
        self,
        srs: str,
        implementation: str,
        testing_report: str
    ) -> str:
        """Analyze defects and recommend appropriate fixes."""

        task = f"""
Analyze the software implementation using the testing report.

SOFTWARE REQUIREMENTS SPECIFICATION:
{srs}

GENERATED IMPLEMENTATION:
{implementation}

SOFTWARE TESTING REPORT:
{testing_report}

Identify the root causes of potential defects.
Recommend prioritized fixes and provide corrected code
snippets wherever the available source code supports them.
"""

        context = """
The Requirements Analyst generated the SRS.
The Developer Agent generated the implementation.
The Testing Agent reviewed the implementation and identified
potential defects.

Your task is to analyze these findings and recommend fixes.
"""

        return self.run(task, context)
