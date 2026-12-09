
import os


# Files and directories we don't want to inspect
IGNORED_DIRS = {
    "venv",
    ".venv",
    "__pycache__",
    ".git",
    "node_modules",
    ".idea"
}

IGNORED_FILES = {
    ".env",
    "id_rsa",
    "id_ed25519"
}


def is_safe_file(file_path):
    """Check whether a file is safe to inspect."""

    filename = os.path.basename(file_path)

    if filename in IGNORED_FILES:
        return False

    if filename.startswith(".env"):
        return False

    return True


def list_project_files(project_path):
    """List project source files."""

    files = []

    for root, dirs, filenames in os.walk(project_path):

        # Ignore unnecessary directories
        dirs[:] = [
            directory for directory in dirs
            if directory not in IGNORED_DIRS
        ]

        for filename in filenames:

            full_path = os.path.join(root, filename)

            if not is_safe_file(full_path):
                continue

            files.append(
                os.path.relpath(full_path, project_path)
            )

    return files


def read_file(project_path, relative_path):
    """Read an individual project file safely."""

    project_root = os.path.realpath(project_path)

    full_path = os.path.realpath(
        os.path.join(project_root, relative_path)
    )

    # Prevent reading files outside the project
    if os.path.commonpath(
        [project_root, full_path]
    ) != project_root:
        raise ValueError("Access outside project is not allowed")

    if not os.path.isfile(full_path):
        raise FileNotFoundError(relative_path)

    if not is_safe_file(full_path):
        raise PermissionError("This file is excluded from inspection")

    # Avoid reading very large files
    if os.path.getsize(full_path) > 100_000:
        raise ValueError("File is too large to inspect")

    with open(full_path, "r", encoding="utf-8") as file:
        return file.read()


def get_project_structure(project_path):
    """Generate a readable project directory structure."""

    files = list_project_files(project_path)

    return "\n".join(files)


def get_dependencies(project_path):
    """Read common Python dependency files."""

    dependency_files = [
        "requirements.txt",
        "pyproject.toml",
        "Pipfile"
    ]

    dependencies = {}

    for filename in dependency_files:

        file_path = os.path.join(project_path, filename)

        if os.path.isfile(file_path):
            dependencies[filename] = read_file(
                project_path,
                filename
            )

    return dependencies
