
"""Extract source files from Developer Agent Markdown output."""

import re
from pathlib import PurePosixPath


ALLOWED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".html", ".css", ".json", ".md",
    ".sql", ".txt", ".yml", ".yaml",
    ".xml", ".sh",
}

BLOCKED_NAMES = {
    ".env",
    "id_rsa",
    "id_ed25519",
}

BLOCKED_DIRECTORIES = {
    "node_modules",
    ".git",
    "venv",
    "__pycache__",
}


def extract_files(markdown_content: str) -> dict:
    """Extract source files from Markdown output."""

    lines = markdown_content.splitlines()
    extracted_files = {}
    index = 0

    while index < len(lines):
        line = lines[index].strip()

        heading_match = re.match(
            r"^#{1,6}\s+`?([^`]+?)`?\s*$",
            line
        )

        if not heading_match:
            index += 1
            continue

        filename = heading_match.group(1).strip()

        # Only consider headings that look like file paths.
        if (
            not filename
            or ("/" not in filename and "\\" not in filename)
        ):
            index += 1
            continue

        index += 1

        # Locate the code block following the filename.
        while index < len(lines):
            if re.match(r"^\s*```", lines[index]):
                break

            if re.match(r"^\s{0,3}#{1,6}\s+", lines[index]):
                break

            index += 1

        if index >= len(lines):
            continue

        if not re.match(r"^\s*```", lines[index]):
            continue

        # Skip opening code fence.
        index += 1
        code_lines = []

        while index < len(lines):
            if re.match(r"^\s*```", lines[index]):
                break

            code_lines.append(lines[index])
            index += 1

        # Skip closing code fence.
        if index < len(lines):
            index += 1

        normalized = filename.replace("\\", "/").strip()
        path = PurePosixPath(normalized)

        # Reject unsafe paths and sensitive files.
        if (
            path.is_absolute()
            or not path.parts
            or ".." in path.parts
            or ":" in normalized
            or path.name in BLOCKED_NAMES
            or any(
                part in BLOCKED_DIRECTORIES
                for part in path.parts
            )
            or path.suffix.lower() not in ALLOWED_EXTENSIONS
        ):
            continue

        code = "\n".join(code_lines).strip()

        if code:
            extracted_files[normalized] = code + "\n"

    return extracted_files
