const $ = (id) => document.getElementById(id);

$("fileInput").addEventListener("change", (event) => {
    const file = event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
        $("code").value = reader.result;
        $("filename").value = file.name;
        const ext = file.name.split(".").pop().toLowerCase();
        const map = { py: "python", js: "javascript", java: "java",
                      c: "c", cpp: "cpp", html: "html", css: "css" };
        if (map[ext]) $("language").value = map[ext];
    };
    reader.readAsText(file);
});

async function analyzeCode() {
    const code = $("code").value;
    const language = $("language").value;
    const filename = $("filename").value;
    const task = $("task").value;
    const status = $("status");
    const result = $("result");
    const btn = $("analyzeBtn");

    if (!code.trim()) {
        status.textContent = "Please enter source code.";
        return;
    }

    status.textContent = "NEXUS AI is analyzing your code...";
    result.textContent = "Processing...";
    $("summary").textContent = "";
    $("downloads").textContent = "";
    btn.disabled = true;

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ code, language, filename, task })
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || "Analysis failed");

        renderSummary(data);
        result.textContent = data.ai_analysis;
        status.textContent = "Analysis completed successfully!";
        loadHistory();
    } catch (error) {
        status.textContent = "Error: " + error.message;
        result.textContent = "Unable to complete analysis.";
    } finally {
        btn.disabled = false;
    }
}

function renderSummary(data) {
    const s = data.static_analysis;
    const box = $("summary");
    box.textContent = "";

    const score = document.createElement("div");
    score.className = "score";
    score.textContent = "Quality Score: " +
        (data.quality_score === null ? "N/A" : data.quality_score + "/100");
    box.appendChild(score);

    const lines = [
        "Syntax: " + s.syntax,
        "Functions found: " + s.functions.length,
        "Ruff issues: " + s.ruff_issues.length
    ];
    lines.forEach((text) => {
        const p = document.createElement("div");
        p.textContent = text;
        box.appendChild(p);
    });
    s.ruff_issues.slice(0, 10).forEach((i) => {
        const p = document.createElement("div");
        p.textContent = `  line ${i.line}: [${i.code}] ${i.message}`;
        box.appendChild(p);
    });

    const dl = $("downloads");
    ["json", "txt"].forEach((k) => {
        const a = document.createElement("a");
        a.href = "/download/" + encodeURIComponent(data.reports[k]);
        a.textContent = "Download " + k.toUpperCase();
        dl.appendChild(a);
    });
}

async function loadHistory() {
    try {
        const res = await fetch("/history");
        const items = await res.json();
        const box = $("history");
        if (!items.length) { box.textContent = "No analyses yet."; return; }

        const table = document.createElement("table");
        const head = table.insertRow();
        ["Time", "File", "Language", "Score", "Reports"].forEach((h) => {
            const th = document.createElement("th");
            th.textContent = h;
            head.appendChild(th);
        });
        items.slice(0, 15).forEach((it) => {
            const row = table.insertRow();
            [new Date(it.timestamp).toLocaleString(), it.filename, it.language,
             it.quality_score === null ? "N/A" : it.quality_score]
                .forEach((v) => { row.insertCell().textContent = v; });
            const cell = row.insertCell();
            [["JSON", it.json_report], ["TXT", it.txt_report]].forEach(([label, name]) => {
                const a = document.createElement("a");
                a.href = "/download/" + encodeURIComponent(name);
                a.textContent = label + " ";
                cell.appendChild(a);
            });
        });
        box.textContent = "";
        box.appendChild(table);
    } catch (e) { /* ignore */ }
}

loadHistory();
