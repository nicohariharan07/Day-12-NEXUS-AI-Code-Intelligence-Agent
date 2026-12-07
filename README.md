
# 🚀 NEXUS AI – Code Intelligence Agent
### Day 12 | AI-Powered Source Code Analysis & Automation

![Project](https://img.shields.io/badge/Project-NEXUS%20AI-blue)
![Day](https://img.shields.io/badge/Day-12-purple)
![Python](https://img.shields.io/badge/Python-3.11+-yellow)
![Flask](https://img.shields.io/badge/Backend-Flask-black)
![Ollama](https://img.shields.io/badge/AI-Ollama-orange)
![n8n](https://img.shields.io/badge/Automation-n8n-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Project Overview

**NEXUS AI – Code Intelligence Agent** is an AI-powered source code analysis system designed to help developers understand, review, debug and improve their code.

The system combines Python-based static analysis, locally hosted Large Language Models (LLMs), Flask REST APIs and n8n workflow automation.

It uses **Ollama with Llama 3** to analyze source code locally without depending on paid AI APIs.

The application accepts source code from users, performs static checks, generates AI-powered analysis and produces structured reports.

### 🎯 Main Objective

To develop an intelligent coding assistant capable of:

- Identifying potential programming errors.
- Explaining source code and functions.
- Suggesting code improvements.
- Identifying potentially unsafe coding patterns.
- Performing automated code reviews.
- Generating structured analysis reports.
- Automating report processing using n8n.

---

## ✨ Key Features

### 1. 🔍 Automated Bug Detection
- Identifies potential errors in source code.
- Detects Python syntax errors.
- Highlights possible runtime problems.
- Provides explanations for identified issues.

### 2. 🧠 AI-Powered Code Explanation
- Explains source code.
- Describes function operations.
- Identifies function parameters.
- Explains program logic.
- Helps developers understand unfamiliar code.

### 3. ⚡ Code Optimization
- Suggests cleaner implementations.
- Identifies inefficient coding patterns.
- Recommends performance improvements.
- Encourages better programming practices.

### 4. 🔐 Security Analysis
- Identifies potentially unsafe coding patterns.
- Flags hardcoded credentials.
- Highlights suspicious programming practices.
- Suggests safer alternatives.

### 5. 📊 Static Code Analysis
- Uses Python AST for syntax validation.
- Extracts function information.
- Integrates Ruff for Python linting.
- Identifies code quality issues.

### 6. 📝 Automated Reports
- Generates JSON analysis reports.
- Stores analysis results locally.
- Maintains structured report information.
- Integrates with n8n for automated processing.

### 7. 🔗 n8n Workflow Automation
- Sends analysis reports through webhooks.
- Processes incoming JSON data.
- Supports automated report handling.
- Allows future integration with databases and notification systems.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | REST API development |
| Ollama | Local AI model execution |
| Llama 3 | AI-powered code analysis |
| n8n | Workflow automation |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |
| Ruff | Python static linting |
| Python AST | Syntax analysis and function extraction |
| JSON | Data exchange and report storage |
| Git | Version control |
| GitHub | Source code hosting |

---

## 🏗️ System Architecture

```mermaid
flowchart TD

A["User Input"] --> B["NEXUS AI Dashboard"]

B --> C["Flask REST API"]

C --> D["Input Validation"]

D --> E["Python Static Analyzer"]

D --> F["Ollama AI Engine"]

E --> G["Static Analysis Results"]

F --> H["AI Analysis Results"]

G --> I["Report Generator"]

H --> I

I --> J["JSON Report"]

J --> K["n8n Webhook"]

K --> L["Automated Workflow"]

L --> M["Analysis History"]
```

---

## 🔄 Project Workflow

1. The user enters source code into the dashboard.
2. The selected programming language and analysis task are collected.
3. The frontend sends the input to the Flask backend.
4. Flask validates the submitted data.
5. Python AST performs syntax validation and function extraction for Python code.
6. Ruff identifies Python linting issues.
7. The source code is sent to the local Ollama Llama 3 model.
8. The AI analyzes the code and generates explanations and recommendations.
9. The report generator creates a structured JSON report.
10. Flask sends the analysis results to the configured n8n webhook.
11. n8n receives and processes the report.
12. The frontend displays the analysis results.

---

## 📂 Project Structure

```text
NEXUS_AI_DAY12/
│
├── app.py
│
├── analyzer.py
│
├── ollama_engine.py
│
├── report_generator.py
│
├── n8n_integration.py
│
├── requirements.txt
│
├── .env
│
├── .gitignore
│
├── dashboard/
│   │
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── reports/
│
├── data/
│   └── history.json
│
└── n8n/
    └── workflow.json
```

---

## ⚙️ System Requirements

### Hardware Requirements

- Windows, Linux or macOS.
- Minimum 8 GB RAM recommended.
- 4-core processor or better recommended.
- Sufficient storage for Python dependencies and local AI models.

### Software Requirements

- Python 3.11 or later.
- Ollama.
- Llama 3 model.
- n8n.
- Git.
- Web browser.
- Visual Studio Code (recommended).

---

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd NEXUS_AI_DAY12
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

For Linux/macOS:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Ollama

Download Ollama from:

https://ollama.com/

Verify installation:

```bash
ollama --version
```

### Step 5: Download Llama 3

```bash
ollama pull llama3
```

Verify available models:

```bash
ollama list
```

### Step 6: Test Ollama

```bash
ollama run llama3
```

Enter a sample prompt:

```text
Explain this Python function:

def add(a, b):
    return a + b
```

If the model generates a response, the local AI engine is ready.

### Step 7: Configure Environment Variables

Create a `.env` file in the root directory.

```env
OLLAMA_URL=http://localhost:11434/api/generate

OLLAMA_MODEL=llama3:latest

FLASK_PORT=8768

N8N_WEBHOOK_URL=http://localhost:5678/webhook/nexus-code-report
```

Update the webhook URL according to your n8n configuration.

### Step 8: Start Ollama

Ensure Ollama is running locally.

```bash
ollama serve
```

If Ollama is already running as a background service, there is no need to start another instance.

### Step 9: Start n8n

```bash
npx n8n
```

Open:

http://localhost:5678

### Step 10: Run the Flask Application

```bash
python app.py
```

Open the application:

http://127.0.0.1:8768

---

## 🖥️ Dashboard Features

The web dashboard provides:

- Programming language selection.
- Source code input.
- File name input.
- Analysis task selection.
- Code review execution.
- AI-generated analysis display.
- Static analysis results.
- Report status.

### Supported Language Options

| Language | Current Analysis |
|---|---|
| Python | AST + Ruff + AI |
| JavaScript | AI review |
| Java | AI review |
| C++ | AI review |
| C | AI review |
| HTML | AI review |
| CSS | AI review |

**Note:** Language-specific static analysis is currently implemented for Python. Other languages are analyzed through AI prompts only.

---

## 🧪 Sample Test Cases

### Test Case 1: Basic Python Function

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Expected Analysis:

- Explains the function.
- Identifies parameters.
- Describes the return statement.
- Reports no obvious issue if none is identified.

### Test Case 2: Division by Zero

```python
def divide(a, b):
    return a / b

print(divide(10, 0))
```

Expected Analysis:

- Identifies a possible ZeroDivisionError.
- Explains the cause.
- Suggests checking the denominator.

### Test Case 3: Hardcoded Password

```python
password = "admin123"

def login():

    if password == "admin123":

        print("Access Granted")
```

Expected Analysis:

- Flags hardcoded credentials.
- Explains the security concern.
- Recommends secure credential management.

### Test Case 4: Syntax Error

```python
def greet():
    print("Hello"
```

Expected Analysis:

- Identifies a Python syntax error.
- Reports the relevant line.
- Explains the missing closing parenthesis.

---

## 📊 Example Analysis Output

```json
{
    "project": "NEXUS AI Code Intelligence",
    "filename": "sample.py",
    "language": "python",
    "static_analysis": {
        "syntax": "Valid",
        "functions": [
            {
                "name": "divide",
                "line": 1,
                "arguments": [
                    "a",
                    "b"
                ]
            }
        ]
    },
    "ai_analysis": "Potential ZeroDivisionError detected. Add a denominator validation check."
}
```

*The above is an illustrative report. Actual AI output depends on the submitted code.*

---

## 🔗 n8n Workflow Integration

### Workflow Name

`NEXUS_AI_DAY12_CODE_INTELLIGENCE`

### Workflow Architecture

```mermaid
flowchart TD

A["Webhook Trigger"] --> B["Validate Report"]

B --> C["Format Analysis"]

C --> D["Save Analysis Record"]

D --> E["Respond to Webhook"]
```

### Webhook Configuration

| Parameter | Value |
|---|---|
| Node | Webhook |
| HTTP Method | POST |
| Path | nexus-code-report |
| Response | Respond to Webhook |
| Data Format | JSON |

### Webhook Payload

```json
{
    "project": "NEXUS AI Code Intelligence",
    "filename": "sample.py",
    "language": "python",
    "quality_score": null,
    "static_analysis": {},
    "ai_analysis": "Code analysis completed"
}
```

### Automation Process

1. Flask sends the report to the n8n webhook.
2. n8n receives the JSON payload.
3. The Code node formats the analysis.
4. The workflow stores or processes the report.
5. The Respond to Webhook node returns a success response.

**Important:** Configure the workflow's storage node separately if persistent n8n-side history is required.

---

## 🔌 API Documentation

### Analyze Source Code

**Endpoint:**

```text
POST /analyze
```

**Base URL:**

```text
http://127.0.0.1:8768
```

### Request Headers

```http
Content-Type: application/json
```

### Request Body

```json
{
    "code": "def add(a, b): return a + b",
    "language": "python",
    "filename": "sample.py",
    "task": "Full code review"
}
```

### Successful Response

```json
{
    "status": "success",
    "filename": "sample.py",
    "language": "python",
    "static_analysis": {},
    "ai_analysis": "Analysis result",
    "report": "reports/sample.json",
    "n8n_integration": {
        "success": true,
        "message": "Report sent successfully."
    }
}
```

The exact response includes the actual static analysis and AI-generated results.

### Possible HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Analysis successful |
| 400 | Invalid input |
| 413 | Code exceeds size limit |
| 500 | Internal application error |

---

## 📁 Report Management

Analysis reports are stored locally.

Example:

```text
reports/
│
├── 20261207_120000_sample.py.json
├── 20261207_121000_login.py.json
└── 20261207_122000_calculator.py.json
```

Each report can contain:

- Project information.
- File name.
- Programming language.
- Timestamp.
- Static analysis results.
- AI analysis.
- Quality score, when enabled.

---

## 🔐 Security Considerations

Security is an important part of the NEXUS AI project.

- Source code is analyzed without executing it.
- User input is validated.
- Input size is restricted.
- The Flask server runs on localhost.
- Environment variables are used for configuration.
- Sensitive configuration files are excluded from GitHub.
- AI-generated suggestions require manual review.
- Source code and embedded prompts are treated as untrusted data.

**Important:** AI-based security analysis is not a substitute for dedicated security scanners or professional security reviews.

---

## 📈 Future Enhancements

The following features can be implemented in future versions:

1. Multi-file project analysis.
2. GitHub repository analysis.
3. Automated code fixing.
4. Downloadable PDF and TXT reports.
5. Advanced code quality scoring.
6. Language-specific static analysis.
7. Code similarity detection.
8. Database-based analysis history.
9. Interactive code editor.
10. Advanced developer analytics dashboard.
11. Pull request code review automation.
12. Multi-model AI support.

---

## 🎓 Learning Outcomes

Through this project, I explored:

- Local Large Language Model integration.
- Python application development.
- REST API development using Flask.
- Source code parsing with Python AST.
- Static code analysis using Ruff.
- AI-powered code review.
- n8n workflow automation.
- Webhook communication.
- JSON data handling.
- Modular software architecture.
- Git and GitHub project management.

---

## 🏆 Project Highlights

| Category | Implementation |
|---|---|
| Project | NEXUS AI Code Intelligence Agent |
| Challenge | Day 12 |
| AI Model | Llama 3 |
| AI Runtime | Ollama |
| Backend | Python + Flask |
| Automation | n8n |
| Frontend | HTML + CSS + JavaScript |
| Static Analysis | Python AST + Ruff |
| API Communication | REST + JSON |
| Deployment | Local environment |
| Cost | Free local tooling |

---

## 👨‍💻 Developer

**NEXUS AI – Day 12 Project**

Developed as part of my daily AI automation and development learning journey.

This project demonstrates how locally hosted AI models, Python and workflow automation can be combined to build useful developer tools.

---

## 📜 License

This project is licensed under the MIT License.

You are free to use, modify and distribute this project under the terms of the license.

---

## ⭐ Support

If you find this project interesting:

- Star the repository.
- Explore the source code.
- Share suggestions.
- Contribute improvements.

**Keep Learning. Keep Building. Keep Innovating.**

# NEXUS AI | DAY 12 🚀

