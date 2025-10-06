#!/usr/bin/env python3
import sys
import os
import re
from pathlib import Path


def resolve_imports(file_path, processed_files=None, project_root=None):
    """
    Recursively resolve imports from a Python file and return the compiled code.

    Args:
        file_path: Path to the file to compile
        processed_files: Set of already processed files to avoid circular imports
        project_root: Root directory of the project

    Returns:
        Compiled code with all imports resolved
    """
    if processed_files is None:
        processed_files = set()

    if project_root is None:
        project_root = Path(file_path).parent
        while (
            not (project_root / "src").exists() and project_root != project_root.parent
        ):
            project_root = project_root.parent

    file_path = Path(file_path).resolve()

    # Avoid circular imports
    if file_path in processed_files:
        return ""

    processed_files.add(file_path)

    with open(file_path, "r") as f:
        content = f.read()

    lines = content.split("\n")
    compiled_lines = []
    imports_to_resolve = []

    for line in lines:
        # Check for 'from xxx import yyy' pattern
        from_import_match = re.match(r"^\s*from\s+([\w.]+)\s+import\s+(.+)$", line)
        if from_import_match:
            module_name = from_import_match.group(1)

            # Skip glider imports (global environment)
            if module_name.startswith("glider"):
                compiled_lines.append(line)
                continue

            # Resolve local imports (e.g., from src.erc20 import erc20)
            if module_name.startswith("src."):
                module_path = module_name.replace(".", "/")
                import_file = project_root / f"{module_path}.py"

                if import_file.exists():
                    imports_to_resolve.append(import_file)
                    continue

        # Check for 'import xxx' pattern
        import_match = re.match(r"^\s*import\s+([\w.]+)$", line)
        if import_match:
            module_name = import_match.group(1)

            # Keep glider imports (global environment)
            if module_name.startswith("glider"):
                compiled_lines.append(line)
                continue

            # Resolve local imports
            if module_name.startswith("src."):
                module_path = module_name.replace(".", "/")
                import_file = project_root / f"{module_path}.py"

                if import_file.exists():
                    imports_to_resolve.append(import_file)
                    continue

        # Keep all other lines
        compiled_lines.append(line)

    # Recursively resolve imports and prepend them
    resolved_code = []
    for import_file in imports_to_resolve:
        resolved = resolve_imports(import_file, processed_files, project_root)
        if resolved:
            resolved_code.append(resolved)

    # Combine resolved imports with current file content
    result = []

    # Add resolved imports first
    if resolved_code:
        result.extend(resolved_code)
        result.append("")  # Add blank line for separation

    # Add current file content
    result.append("\n".join(compiled_lines))

    return "\n".join(result)


def find_target_function(content):
    """
    Find and extract the content of the function decorated with <TARGET> or named 'query'.

    Returns the entire compiled file if no specific target is found.
    """
    # For now, we'll return the entire content as the target
    # In Glider environment, typically the 'query' function is the entry point
    return content


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 compile.py <path_to_file.py>", file=sys.stderr)
        sys.exit(1)

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found", file=sys.stderr)
        sys.exit(1)

    # Compile the file
    compiled_code = resolve_imports(input_file)

    # Extract target function if needed
    output = find_target_function(compiled_code)

    # Print the compiled output
    print(output)


if __name__ == "__main__":
    main()
