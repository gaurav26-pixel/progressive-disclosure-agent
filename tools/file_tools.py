import json
from pathlib import Path

RULES_DIR = Path("workspace/rules")


def list_available_context() -> str:
    """Return a lightweight index of all markdown files (including subfolders)."""
    index = []
    for file_path in sorted(RULES_DIR.rglob("*.md")):
        rel_path = file_path.relative_to(RULES_DIR).as_posix()
        with file_path.open("r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
            summary = " | ".join(lines[:2]) if lines else "No summary available."
        index.append({"file": rel_path, "summary": summary})
    return json.dumps(index, indent=2)


def search_in_files(keyword: str) -> str:
    """Search for a keyword across all rule files and return matching lines."""
    matches = []
    kw = keyword.lower()
    for file_path in sorted(RULES_DIR.rglob("*.md")):
        rel_path = file_path.relative_to(RULES_DIR).as_posix()
        lines = file_path.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, start=1):
            if kw in line.lower():
                matches.append({"file": rel_path, "line": idx, "text": line.strip()})
                if len(matches) >= 15:
                    return json.dumps(matches, indent=2)
    if not matches:
        return f"No matches found for '{keyword}'."
    return json.dumps(matches, indent=2)


def read_section(filename: str, heading: str) -> str:
    """Read only a specific markdown section (## Heading) from a file."""
    base = RULES_DIR.resolve()
    safe_path = (base / filename).resolve()

    if not safe_path.is_relative_to(base) or not safe_path.is_file():
        return f"Error: File '{filename}' not found."

    lines = safe_path.read_text(encoding="utf-8").splitlines()
    target = heading.strip().lower()
    capturing = False
    section_lines = []

    for line in lines:
        if line.startswith("## "):
            if capturing:
                break
            if target in line[3:].strip().lower():
                capturing = True
        if capturing:
            section_lines.append(line)

    if not section_lines:
        available = [l[3:].strip() for l in lines if l.startswith("## ")]
        return f"Section '{heading}' not found. Available sections: {available}"

    return "\n".join(section_lines)


def read_full_file(filename: str) -> str:
    """Read the full content of a specific rule file by its relative path."""
    base = RULES_DIR.resolve()
    safe_path = (base / filename).resolve()

    if not safe_path.is_relative_to(base) or not safe_path.is_file():
        return f"Error: File '{filename}' not found."

    return safe_path.read_text(encoding="utf-8")


TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "list_available_context",
            "description": "List all available rule and policy files with their 1-line summaries.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_files",
            "description": "Search for a specific keyword across all rule files to find where a topic is mentioned.",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "Single keyword or short phrase to search for (e.g., 'pagination', 'stipend', 'JWT').",
                    }
                },
                "required": ["keyword"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_section",
            "description": "Read only a specific '## Heading' section from a large rule file to save tokens.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "Relative path of the file (e.g., 'hr/employee_handbook.md').",
                    },
                    "heading": {
                        "type": "string",
                        "description": "The section heading name to read (e.g., 'Parental Leave').",
                    },
                },
                "required": ["filename", "heading"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_full_file",
            "description": "Read the full contents of a short rule file using its relative path.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "Relative path of the file from list_available_context.",
                    }
                },
                "required": ["filename"],
            },
        },
    },
]