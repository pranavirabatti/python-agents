
import ast
import os

from finding_models import Finding


DANGEROUS_FUNCTIONS = {
    "eval": "Executing dynamically supplied expressions can lead to arbitrary code execution.",
    "exec": "Executing dynamically supplied code can lead to arbitrary code execution."
}


def find_security_issues(project_path):

    findings = []

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [
            directory for directory in dirs
            if directory not in {
                "venv", ".venv", "__pycache__", ".git", "node_modules"
            }
        ]

        for filename in files:

            if not filename.endswith(".py"):
                continue

            file_path = os.path.join(root, filename)

            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    source = file.read()

                tree = ast.parse(source)

            except (OSError, UnicodeError, SyntaxError):
                continue

            for node in ast.walk(tree):

                if not isinstance(node, ast.Call):
                    continue

                if not isinstance(node.func, ast.Name):
                    continue

                function_name = node.func.id

                if function_name not in DANGEROUS_FUNCTIONS:
                    continue

                findings.append(
                    Finding(
                        agent="Security Static Analyzer",
                        category="security",
                        severity="high",
                        status="potential",
                        file=os.path.relpath(file_path, project_path),
                        line=node.lineno,
                        problem=f"Potentially unsafe use of {function_name}()",
                        evidence=ast.get_source_segment(source, node) or "",
                        explanation=DANGEROUS_FUNCTIONS[function_name],
                        suggested_fix="Avoid executing dynamically supplied code. Use a safe alternative.",
                        confidence=0.95
                    )
                )

    return findings
