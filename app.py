import os

import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, send_from_directory

load_dotenv()

from analyzer import analyze_python, calculate_quality_score, not_analyzed
from ollama_engine import analyze_with_ai
from report_generator import REPORT_DIR, load_history, save_report

app = Flask(__name__, template_folder="dashboard", static_folder="dashboard")

MAX_CODE_SIZE = 50000
SUPPORTED = {"python", "javascript", "java", "cpp", "c", "html", "css"}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    language = str(data.get("language", "python")).lower()
    filename = str(data.get("filename", "sample.py"))
    task = str(data.get("task", "Full code review"))

    if not isinstance(code, str) or not code.strip():
        return jsonify({"error": "Please provide source code."}), 400
    if len(code) > MAX_CODE_SIZE:
        return jsonify({"error": f"Code too large (max {MAX_CODE_SIZE} characters)."}), 400
    if language not in SUPPORTED:
        return jsonify({"error": f"Unsupported language: {language}"}), 400

    # Static analysis (Python only for now). Code is never executed.
    if language == "python":
        static_result = analyze_python(code)
        quality_score = calculate_quality_score(static_result)
    else:
        static_result = not_analyzed(language)
        quality_score = None

    try:
        ai_result = analyze_with_ai(code, language, task)
    except RuntimeError as error:
        return jsonify({"error": str(error)}), 502

    files = save_report(filename, language, task, static_result, ai_result, quality_score)

    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    if webhook_url:
        try:
            requests.post(
                webhook_url,
                json={
                    "filename": filename,
                    "language": language,
                    "static_analysis": static_result,
                    "ai_analysis": ai_result,
                },
                timeout=10,
            )
        except requests.exceptions.RequestException as error:
            print("n8n notification failed:", error)

    return jsonify({
        "filename": filename,
        "language": language,
        "task": task,
        "quality_score": quality_score,
        "static_analysis": static_result,
        "ai_analysis": ai_result,
        "reports": files,
    })


@app.route("/history")
def history():
    return jsonify(load_history()[::-1])


@app.route("/download/<path:name>")
def download(name):
    name = os.path.basename(name)
    if not name.endswith((".json", ".txt")):
        return jsonify({"error": "Invalid file type."}), 400
    return send_from_directory(os.path.abspath(REPORT_DIR), name, as_attachment=True)


if __name__ == "__main__":
    port = int(os.getenv("FLASK_PORT", "8768"))
    app.run(host="127.0.0.1", port=port, debug=False)
