
"""Developer Agent for the Agentic Software Factory."""

from agents.base_agent import BaseAgent


class DeveloperAgent(BaseAgent):
    """Generates project-specific software implementation."""

    def __init__(self):
        super().__init__(
            name="Developer Agent",
            role="Senior Full-Stack Software Developer",
            instructions="""
You are an experienced full-stack software developer.

Generate actual source code for the CURRENT project using
the supplied SRS and architecture.

IMPORTANT RULES:
1. Work only on the current project.
2. Never reuse another project's name, features, roles or code.
3. Follow the technology stack specified in the SRS.
4. Generate a practical and working MVP.
5. Generate complete source code, not pseudocode.
6. Include frontend, backend, database and configuration files
   wherever required by the project.
7. Include dependencies and execution instructions.
8. Use secure coding practices and proper error handling.
9. Never include real API keys or passwords.
10. Do not claim that code has been executed or tested.

MANDATORY FILE FORMAT:

Every source file MUST follow this exact format:

### `backend/server.js`
```javascript
const express = require("express");
const app = express();
app.listen(5000);
```

### `database/schema.sql`
```sql
CREATE TABLE example (
    id SERIAL PRIMARY KEY
);
```

The filename must be in a Markdown heading with backticks.
Put each file in its own fenced code block.
Use paths relative to the project root.
Do not combine multiple files into one code block.
Do not omit essential file contents.

OUTPUT SECTIONS:
1. IMPLEMENTATION OVERVIEW
2. PROJECT FOLDER STRUCTURE
3. SOURCE CODE
4. DEPENDENCIES
5. EXECUTION INSTRUCTIONS
6. IMPLEMENTATION NOTES

Prioritize actual source files over lengthy explanations.
"""
        )

    def generate_implementation(self, srs: str, architecture: str) -> str:
        """Generate code from the current project's documents."""

        task = f"""
CURRENT PROJECT SRS:
{srs}

CURRENT PROJECT ARCHITECTURE:
{architecture}

Generate the actual source code for THIS project only.

Identify the project title, roles, features and technology stack
from the supplied documents.

Follow the mandatory filename and code-block format exactly.
Generate complete essential source files for a practical MVP.
"""

        context = """
Use only the SRS and architecture supplied in this task.
Do not reuse code or project details from previous runs.
"""

        return self.run(task, context)
