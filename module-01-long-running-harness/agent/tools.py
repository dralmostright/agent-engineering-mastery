from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "module-01-long-running-harness"

print(ROOT)
print(PROJECT)


def safe_path(relative_path):
    """Resolve a path and reject locations outside permitted areas."""
    target = (ROOT / relative_path).resolve()

    allowed = (
        target == ROOT
        or target == PROJECT
        or PROJECT in target.parents
        or target == ROOT / "README.md"
    )

    if not allowed:
        raise ValueError(
            "Access denied: path is outside permitted project areas."
        )

    if any(
        part in {".git", ".venv", "__pycache__"}
        for part in target.parts
    ):
        raise ValueError("Access denied: protected directory.")

    return target




def list_files(directory="."):
    """List files in a permitted project directory."""
    try:
        folder = safe_path(directory)

        if not folder.is_dir():
            return f"Not a directory: {directory}"

        files = [
            str(path.relative_to(ROOT))
            for path in sorted(folder.rglob("*"))
            if path.is_file()
            and not any(
                part in {".git", ".venv", "__pycache__"}
                for part in path.parts
            )
        ]

        return "\n".join(files) if files else "Directory is empty."

    except Exception as error:
        return f"Error: {error}"


def read_file(path):
    """Read a text file from the permitted project areas."""
    try:
        target = safe_path(path)

        if not target.is_file():
            return f"File does not exist: {path}"

        return target.read_text(encoding="utf-8")

    except Exception as error:
        return f"Error: {error}"


def write_file(path, content):
    """Create or update a text file in the permitted project areas."""
    try:
        target = safe_path(path)

        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

        return f"Successfully wrote: {path}"

    except Exception as error:
        return f"Error: {error}"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a permitted project directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "Project-relative directory."
                    }
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file from the project.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"}
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write a text file inside the permitted project areas.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["path", "content"]
            }
        }
    }
]

AVAILABLE_FUNCTIONS = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
}
