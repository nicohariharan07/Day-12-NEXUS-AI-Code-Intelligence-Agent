# NEXUS AI – Day 12: Code Intelligence Agent

Local AI code reviewer: bug detection, explanations, optimization, security review,
quality score, JSON/TXT reports. Runs fully offline with Ollama (Llama 3).

## Setup (Windows)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama serve          (separate terminal; ollama pull llama3 if needed)
python app.py
```
Open http://127.0.0.1:8768

## Linux/macOS
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## n8n (optional)
1. Run `npx n8n`, open http://localhost:5678
2. Import `n8n/workflow.json`, activate it
3. Uncomment `N8N_WEBHOOK_URL` in `.env`

## Structure
- app.py – Flask API (/analyze, /history, /download)
- analyzer.py – ast + Ruff static analysis, quality score
- ollama_engine.py – Llama 3 via Ollama
- report_generator.py – JSON/TXT reports + history
- dashboard/ – HTML/CSS/JS UI

## Notes
- Static checks (ast/Ruff) are Python-only; other languages get AI review only.
- Submitted code is never executed. Server binds to localhost only.
- Quality score is an indicative heuristic.
