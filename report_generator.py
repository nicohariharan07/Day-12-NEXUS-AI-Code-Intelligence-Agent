import json
import os
import re
from datetime import datetime

REPORT_DIR = "reports"
HISTORY_FILE = os.path.join("data", "history.json")


def _safe(name):
    name = os.path.basename(name or "sample")
    return re.sub(r"[^A-Za-z0-9._-]", "_", name)[:80] or "sample"


def save_report(filename, language, task, static_result, ai_result, quality_score):
    os.makedirs(REPORT_DIR, exist_ok=True)
    now = datetime.now()
    base = f"{now.strftime('%Y%m%d_%H%M%S')}_{_safe(filename)}"

    report = {
        "project": "NEXUS AI Code Intelligence",
        "filename": filename,
        "language": language,
        "task": task,
        "timestamp": now.isoformat(),
        "quality_score": quality_score,
        "static_analysis": static_result,
        "ai_analysis": ai_result,
    }

    json_name = base + ".json"
    txt_name = base + ".txt"

    with open(os.path.join(REPORT_DIR, json_name), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    lines = [
        "NEXUS AI - CODE INTELLIGENCE REPORT",
        "=" * 40,
        f"File      : {filename}",
        f"Language  : {language}",
        f"Task      : {task}",
        f"Time      : {report['timestamp']}",
        f"Quality   : {quality_score if quality_score is not None else 'N/A'}",
        f"Syntax    : {static_result.get('syntax')}",
        "",
        "FUNCTIONS",
        "-" * 40,
    ]
    for fn in static_result.get("functions", []):
        lines.append(f"  {fn['name']}({', '.join(fn['arguments'])}) - line {fn['line']}")
    lines += ["", "RUFF ISSUES", "-" * 40]
    for i in static_result.get("ruff_issues", []):
        lines.append(f"  line {i['line']}: [{i['code']}] {i['message']}")
    if static_result.get("ruff_note"):
        lines.append("  " + static_result["ruff_note"])
    lines += ["", "AI ANALYSIS", "-" * 40, ai_result, ""]

    with open(os.path.join(REPORT_DIR, txt_name), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    _append_history({
        "timestamp": report["timestamp"],
        "filename": filename,
        "language": language,
        "task": task,
        "quality_score": quality_score,
        "json_report": json_name,
        "txt_report": txt_name,
    })

    return {"json": json_name, "txt": txt_name}


def _append_history(entry):
    os.makedirs("data", exist_ok=True)
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            history = json.load(f)
        if not isinstance(history, list):
            history = []
    except (OSError, json.JSONDecodeError):
        history = []
    history.append(entry)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history[-200:], f, indent=4, ensure_ascii=False)


def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []
