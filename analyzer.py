
import ast


def analyze_code(source_code):
    """Review Python source code without executing it."""

    issues = []

    # Check for syntax errors
    try:
        tree = ast.parse(source_code)
    except SyntaxError as error:
        issues.append({
            "severity": "Error",
            "line": error.lineno,
            "message": f"Syntax error: {error.msg}"
        })

        return {
            "valid": False,
            "issues": issues,
            "summary": "Syntax error found. Fix it before further review."
        }

    # Check for common coding problems
    for node in ast.walk(tree):

        # Detect bare except statements
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            issues.append({
                "severity": "Warning",
                "line": node.lineno,
                "message": "Avoid bare except. Catch a specific exception."
            })

        # Detect eval() and exec()
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                issues.append({
                    "severity": "Warning",
                    "line": node.lineno,
                    "message": f"Avoid using {node.func.id}() with untrusted input."
                })

        # Detect functions that are too long
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.end_lineno and node.end_lineno - node.lineno > 50:
                issues.append({
                    "severity": "Info",
                    "line": node.lineno,
                    "message": f"Function '{node.name}' is long. Consider splitting it."
                })

    # Check line length
    for line_number, line in enumerate(source_code.splitlines(), start=1):
        if len(line) > 100:
            issues.append({
                "severity": "Info",
                "line": line_number,
                "message": "This line is longer than 100 characters."
            })

    return {
        "valid": True,
        "issues": issues,
        "summary": (
            f"Review complete. Found {len(issues)} potential issue(s)."
            if issues
            else "No issues found by the current static checks."
        )
    }

