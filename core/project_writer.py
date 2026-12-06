
"""Safely write human-approved generated source files."""

import re
from pathlib import Path, PurePosixPath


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


class ProjectWriter:
    """Writes approved generated files into a separate project folder."""

    def __init__(self):
        self.project_root = Path(__file__).resolve().parent.parent
        self.output_root = self.project_root / "generated_projects"

    def _validate_project_name(self, project_name):
        """Allow only simple folder names."""

        if not isinstance(project_name, str):
            raise ValueError("Project name must be text.")

        project_name = project_name.strip()

        if not re.fullmatch(r"[A-Za-z0-9_-]{1,60}", project_name):
            raise ValueError(
                "Use only letters, numbers, hyphens and underscores "
                "in the project name."
            )

        return project_name

    def _validate_file_path(self, filename):
        """Reject unsafe paths and unsupported file types."""

        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("Invalid filename.")

        normalized = filename.replace("\\", "/")
        path = PurePosixPath(normalized)

        if (
            path.is_absolute()
            or not path.parts
            or ".." in path.parts
            or ":" in normalized
            or path.name in BLOCKED_NAMES
            or any(part in BLOCKED_DIRECTORIES for part in path.parts)
        ):
            raise ValueError(f"Unsafe file path: {filename}")

        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {filename}")

        return path

    def write_project_files(
        self,
        files,
        project_name,
        approved=False,
    ):
        """Write extracted files only after explicit human approval."""

        if approved is not True:
            raise PermissionError(
                "Human approval is required before writing project files."
            )

        if not isinstance(files, dict) or not files:
            raise ValueError("No generated files were provided.")

        project_name = self._validate_project_name(project_name)

        # Validate every file before creating anything.
        validated_files = {}

        for filename, content in files.items():
            relative_path = self._validate_file_path(filename)

            if not isinstance(content, str):
                raise ValueError(
                    f"File content must be text: {filename}"
                )

            validated_files[relative_path] = content

        # Create the output directory.
        self.output_root.mkdir(parents=True, exist_ok=True)

        project_folder = self.output_root / project_name

        # Never overwrite an existing project.
        if project_folder.exists():
            raise FileExistsError(
                f"Project already exists: {project_folder}"
            )

        # Create a new, separate project directory.
        project_folder.mkdir()

        created_files = []

        try:
            for relative_path, content in validated_files.items():
                destination = project_folder.joinpath(*relative_path.parts)

                # Confirm the destination remains inside the project folder.
                destination_resolved = destination.resolve()
                project_resolved = project_folder.resolve()

                if not destination_resolved.is_relative_to(project_resolved):
                    raise ValueError(
                        f"File path escapes the project folder: {relative_path}"
                    )

                destination.parent.mkdir(parents=True, exist_ok=True)

                # Exclusive creation prevents accidental overwriting.
                with destination.open(
                    "x",
                    encoding="utf-8",
                    newline="\n",
                ) as file:
                    file.write(content)

                created_files.append(
                    str(destination.relative_to(self.project_root))
                )

        except Exception:
            # Remove only the new project folder created by this operation.
            import shutil
            shutil.rmtree(project_folder, ignore_errors=True)
            raise

        return {
            "project_name": project_name,
            "project_folder": str(
                project_folder.relative_to(self.project_root)
            ),
            "files_created": created_files,
            "total_files": len(created_files),
            "status": "success",
        }
