
import ast

from project_tools import list_project_files, read_file
from finding_models import Finding


def get_constant_value(node):
    """Return a literal value, or None if it is not a literal."""
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError):
        return None


def find_division_by_zero(project_path):

    findings = []

    files = list_project_files(project_path)
    python_files = [name for name in files if name.endswith(".py")]

    for filename in python_files:

        source = read_file(project_path, filename)

        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue

        functions = {}

        # Find functions and their division operations.
        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                parameters = [
                    arg.arg
                    for arg in node.args.posonlyargs + node.args.args
                ]

                divisions = []

                for child in ast.walk(node):

                    if isinstance(child, ast.BinOp) and isinstance(child.op, ast.Div):

                        if isinstance(child.right, ast.Constant) and child.right.value == 0:
                            divisions.append((None, child))

                        elif isinstance(child.right, ast.Name):
                            if child.right.id in parameters:
                                divisions.append((child.right.id, child))

                functions[node.name] = {
                    "parameters": parameters,
                    "divisions": divisions
                }

        # Find calls that pass zero to a division parameter.
        for node in ast.walk(tree):

            if not isinstance(node, ast.Call):
                continue

            if not isinstance(node.func, ast.Name):
                continue

            function = functions.get(node.func.id)

            if not function:
                continue

            arguments = {}

            for index, argument in enumerate(node.args):

                if index < len(function["parameters"]):
                    parameter = function["parameters"][index]
                    arguments[parameter] = get_constant_value(argument)

            for keyword in node.keywords:

                if keyword.arg in function["parameters"]:
                    arguments[keyword.arg] = get_constant_value(keyword.value)

            for parameter, division_node in function["divisions"]:

                if parameter is None:
                    is_zero = True
                else:
                    is_zero = arguments.get(parameter) == 0

                if is_zero:

                    division_evidence = (
                        ast.get_source_segment(source, division_node) or ""
                    )

                    call_evidence = (
                        ast.get_source_segment(source, node) or ""
                    )

                    findings.append(
                        Finding(
                            agent="General Static Analyzer",
                            category="static_analysis",
                            severity="high",
                            status="potential",
                            file=filename,
                            line=division_node.lineno,
                            problem="Potential division by zero",
                            evidence=(
                                f"Division: {division_evidence}; "
                                f"Call: {call_evidence}"
                            ),
                            explanation=(
                                f"Function '{node.func.id}' divides by "
                                f"parameter '{parameter}', and this call "
                                f"passes zero."
                            ),
                            suggested_fix=(
                                "Validate the divisor before performing "
                                "the division."
                            ),
                            confidence=0.95
                        )
                    )

    return findings
