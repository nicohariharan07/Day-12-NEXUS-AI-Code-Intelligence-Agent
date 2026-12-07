import ast
import json
import os
import subprocess
import sys
import tempfile


def analyze_python(code):
    results = {
        "syntax": "Valid",
        "functions": [],
        "ruff_issues": [],
        "ruff_note": "",
    }

    # Syntax validation and function extraction
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                results["functions"].append({
                    "name": node.name,
                    "line": node.lineno,
                    "arguments": [arg.arg for arg in node.args.args],
                })
    except SyntaxError as error:
        results["syntax"] = f"Syntax Error: {error.msg} at line {error.lineno}"
        return results

    # Ruff static analysis (code is never executed)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", encoding="utf-8", delete=False
        ) as file:
            file.write(code)
            temp_path = file.name

        process = subprocess.run(
            [sys.executable, "-m", "ruff", "check",
             "--output-format", "json", temp_path],
            capture_output=True, text=True, timeout=15,
        )

        try:
            issues = json.loads(process.stdout or "[]")
            for item in issues:
                results["ruff_issues"].append({
                    "code": item.get("code"),
                    "message": item.get("message"),
                    "line": (item.get("location") or {}).get("row"),
                })
        except json.JSONDecodeError:
            results["ruff_note"] = (
                "Ruff unavailable: " + (process.stderr or "").strip()[:200]
            )
    except (subprocess.TimeoutExpired, OSError) as error:
        results["ruff_note"] = f"Ruff skipped: {error}"
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    return results


def not_analyzed(language):
    return {
        "syntax": f"Not checked (AI review only for {language})",
        "functions": [],
        "ruff_issues": [],
        "ruff_note": "",
    }


def calculate_quality_score(result):
    """Indicative heuristic score, not an industry-standard measure."""
    score = 100
    if result["syntax"].startswith("Syntax Error"):
        score -= 50
    issues = result.get("ruff_issues", [])
    score -= min(len(issues) * 5, 40)
    return max(0, score)
