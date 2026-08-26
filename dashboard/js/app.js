// Global Chart instances
let chartMonthlyTrend = null;
let chartDeptSpend = null;

const PAGE_META = {
    overview: { title: "Executive Overview", subtitle: "Real-time AI spend, token consumption & savings" },
    sandbox: { title: "AI Gateway Sandbox", subtitle: "Test prompt instructions, complexity analysis & smart model rerouting" },
    policies: { title: "Governance Policies", subtitle: "Configure cost vs quality priority weights & routing rules" },
    budgets: { title: "Budgets & Governance Alerts", subtitle: "Department spend limits & alert triggers" },
    apikeys: { title: "Applications & API Keys", subtitle: "Manage enterprise API keys connecting internal apps" },
    telemetry: { title: "Telemetry Audit Logs", subtitle: "Real-time audit log of incoming requests, routing decisions & savings" }
};

document.addEventListener("DOMContentLoaded", () => {
    lucide.createIcons();
    fetchKPIs();
    fetchChartData();
    fetchBudgets();
    fetchApiKeys();
    fetchTelemetryLogs();
});

// Tab Switcher with Header Title updates
function switchTab(tabId) {
    document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
    document.querySelectorAll(".nav-item").forEach(el => el.classList.remove("active"));

    const targetTab = document.getElementById(`tab-${tabId}`);
    const targetNav = document.getElementById(`nav-${tabId}`);

    if (targetTab) targetTab.classList.remove("hidden");
    if (targetNav) targetNav.classList.add("active");

    const meta = PAGE_META[tabId] || PAGE_META.overview;
    document.getElementById("page-title").innerText = meta.title;
    document.getElementById("page-subtitle").innerText = meta.subtitle;

    lucide.createIcons();
}

function refreshCurrentTab() {
    fetchKPIs();
    fetchChartData();
    fetchBudgets();
    fetchTelemetryLogs();
}

// Fetch Executive KPIs
async function fetchKPIs() {
    try {
        const res = await fetch("/api/v1/dashboard/kpis");
        if (!res.ok) return;
        const data = await res.json();

        document.getElementById("kpi-total-spend").innerText = `$${data.total_spend_usd.toLocaleString('en-US', {minimumFractionDigits: 2})}`;
        document.getElementById("kpi-total-savings").innerText = `$${data.potential_savings_usd.toLocaleString('en-US', {minimumFractionDigits: 2})}`;
        document.getElementById("kpi-opt-rate").innerText = `${data.optimization_rate_percent}%`;
        document.getElementById("kpi-total-requests").innerText = data.total_requests.toLocaleString();
    } catch (err) {
        console.error("Error fetching KPIs:", err);
    }
}

// Fetch Chart Data
async function fetchChartData() {
    try {
        const res = await fetch("/api/v1/dashboard/charts");
        if (!res.ok) return;
        const data = await res.json();

        renderMonthlyTrendChart(data.monthly_trend);
        renderDeptSpendChart(data.department_distribution);
    } catch (err) {
        console.error("Error fetching chart data:", err);
    }
}

// Render Chart 1: Monthly Trend
function renderMonthlyTrendChart(trendData) {
    const canvas = document.getElementById("chart-monthly-trend");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (chartMonthlyTrend) chartMonthlyTrend.destroy();

    chartMonthlyTrend = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: trendData.map(d => d.month),
            datasets: [
                {
                    label: 'Actual Spend ($)',
                    data: trendData.map(d => d.spend),
                    backgroundColor: 'rgba(99, 102, 241, 0.8)',
                    borderColor: '#6366f1',
                    borderWidth: 1,
                    borderRadius: 4
                },
                {
                    label: 'Automated Savings ($)',
                    data: trendData.map(d => d.savings),
                    backgroundColor: 'rgba(16, 185, 129, 0.8)',
                    borderColor: '#10b981',
                    borderWidth: 1,
                    borderRadius: 4
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#9ca3af', font: { family: 'Plus Jakarta Sans', size: 12 } } }
            },
            scales: {
                x: { ticks: { color: '#9ca3af' }, grid: { color: 'rgba(31, 41, 55, 0.4)' } },
                y: { ticks: { color: '#9ca3af' }, grid: { color: 'rgba(31, 41, 55, 0.4)' } }
            }
        }
    });
}

// Render Chart 2: Department Spend Distribution
function renderDeptSpendChart(deptData) {
    const canvas = document.getElementById("chart-dept-spend");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (chartDeptSpend) chartDeptSpend.destroy();

    chartDeptSpend = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: deptData.map(d => d.department),
            datasets: [{
                data: deptData.map(d => d.spend),
                backgroundColor: [
                    '#6366f1', '#8b5cf6', '#ec4899', '#f43f5e', '#10b981', '#3b82f6', '#f59e0b'
                ],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'right', labels: { color: '#9ca3af', font: { family: 'Plus Jakarta Sans', size: 12 } } }
            }
        }
    });
}

// Fill Sample Presets
function fillPreset(type) {
    const promptInput = document.getElementById("sb-prompt");
    const modelSelect = document.getElementById("sb-requested-model");

    if (type === 'email') {
        promptInput.value = "Write a short, professional email requesting leave for tomorrow due to a doctor appointment.";
        modelSelect.value = "gpt-4o";
    } else if (type === 'code') {
        promptInput.value = "Refactor this SQL query to use window functions and optimize performance for a 10M row PostgreSQL table with recursive CTEs and index tuning.";
        modelSelect.value = "gpt-4o";
    } else if (type === 'legal') {
        promptInput.value = "Review the following non-disclosure agreement clause for liability indemnification risks under Delaware corporate law.";
        modelSelect.value = "claude-opus";
    }
}

// Live Gateway Sandbox Form Submit
async function handleSandboxSubmit(e) {
    e.preventDefault();

    const btn = document.getElementById("sb-submit-btn");
    const outputContainer = document.getElementById("sb-output-container");
    const statusBadge = document.getElementById("sb-status-badge");

    const prompt = document.getElementById("sb-prompt").value;
    const preferred_model = document.getElementById("sb-requested-model").value;
    const department = document.getElementById("sb-dept").value;

    btn.disabled = true;
    btn.innerHTML = `<i data-lucide="loader" class="w-4 h-4 animate-spin"></i> Processing Request...`;
    lucide.createIcons();

    statusBadge.className = "badge badge-indigo";
    statusBadge.innerText = "Optimizing Request...";

    try {
        const res = await fetch("/api/v1/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt, preferred_model, department })
        });

        if (!res.ok) throw new Error("Gateway API request failed");
        const data = await res.json();
        const opt = data.optimization;

        statusBadge.className = opt.optimization_applied ? "badge badge-emerald" : "badge badge-blue";
        statusBadge.innerText = opt.optimization_applied ? "Auto-Routed & Saved Cost" : "Executed Standard Route";

        outputContainer.innerHTML = `
            <div class="p-5 rounded-xl ${opt.optimization_applied ? 'bg-emerald-950/20 border-emerald-500/40' : 'bg-dark-900 border-slate-800'} border space-y-4">
                <div class="flex justify-between items-start">
                    <div>
                        <span class="text-xs uppercase tracking-wider font-bold ${opt.optimization_applied ? 'text-emerald-400' : 'text-slate-400'}">Optimization Decision</span>
                        <h4 class="text-base font-bold text-white mt-0.5">${opt.recommendation}</h4>
                    </div>
                    <span class="badge ${opt.estimated_complexity === 'Simple' ? 'badge-emerald' : opt.estimated_complexity === 'Medium' ? 'badge-amber' : 'badge-rose'}">
                        ${opt.estimated_complexity} Complexity
                    </span>
                </div>

                <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 py-3 border-y border-slate-800/80 text-xs">
                    <div>
                        <span class="text-slate-400 block mb-0.5">Requested</span>
                        <strong class="text-slate-200 font-mono">${opt.requested_model}</strong>
                    </div>
                    <div>
                        <span class="text-slate-400 block mb-0.5">Selected Model</span>
                        <strong class="text-indigo-400 font-mono">${opt.selected_model}</strong>
                    </div>
                    <div>
                        <span class="text-slate-400 block mb-0.5">Actual Cost</span>
                        <strong class="text-white font-mono">$${opt.actual_cost_usd.toFixed(6)}</strong>
                    </div>
                    <div>
                        <span class="text-emerald-400 block font-bold mb-0.5">Dollar Savings</span>
                        <strong class="text-emerald-400 font-mono">$${opt.estimated_savings_usd.toFixed(6)} (${opt.savings_percentage}%)</strong>
                    </div>
                </div>

                <div>
                    <span class="text-xs font-bold text-slate-400 uppercase tracking-wider block mb-1.5">Simulated LLM Response</span>
                    <div class="p-3 rounded-lg bg-dark-950 border border-slate-800 text-xs font-mono text-slate-300">
                        ${data.response}
                    </div>
                </div>
            </div>
        `;

        fetchKPIs();
        fetchTelemetryLogs();

    } catch (err) {
        console.error("Sandbox Error:", err);
        outputContainer.innerHTML = `<div class="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 text-rose-300 text-sm">Failed to execute gateway request. Verify backend connection.</div>`;
    } finally {
        btn.disabled = false;
        btn.innerHTML = `<i data-lucide="zap" class="w-4 h-4"></i><span>Run & Optimize Request</span>`;
        lucide.createIcons();
    }
}

// Fetch Budgets & Alerts
async function fetchBudgets() {
    try {
        const res = await fetch("/api/v1/budgets");
        if (!res.ok) return;
        const budgets = await res.json();
        const container = document.getElementById("budgets-container");

        container.innerHTML = budgets.map(b => {
            const isWarning = b.status === "Warning";
            const isExceeded = b.status === "Exceeded";
            const statusBadge = isExceeded ? "badge-rose" : isWarning ? "badge-amber" : "badge-emerald";
            const barColor = isExceeded ? "bg-rose-500" : isWarning ? "bg-amber-500" : "bg-indigo-500";

            return `
                <div class="card p-5">
                    <div class="flex justify-between items-center mb-3">
                        <h4 class="font-bold text-white text-base">${b.department}</h4>
                        <span class="badge ${statusBadge}">${b.status}</span>
                    </div>
                    <div class="space-y-1.5 mb-3">
                        <div class="flex justify-between text-xs text-slate-400">
                            <span>Monthly Spend</span>
                            <span class="font-mono text-white">$${b.current_spend_usd.toFixed(2)} / $${b.monthly_budget_usd.toFixed(2)}</span>
                        </div>
                        <div class="w-full bg-dark-950 rounded-full h-2 overflow-hidden border border-slate-800">
                            <div class="${barColor} h-full transition-all duration-500" style="width: ${Math.min(100, b.usage_percentage)}%"></div>
                        </div>
                    </div>
                    <p class="text-[11px] text-slate-400">${b.usage_percentage}% of threshold budget consumed.</p>
                </div>
            `;
        }).join("");
    } catch (err) {
        console.error("Error fetching budgets:", err);
    }
}

// Policy Sliders
function updatePolicyUI() {
    document.getElementById("val-cost-weight").innerText = `${document.getElementById("slider-cost").value}%`;
    document.getElementById("val-quality-weight").innerText = `${document.getElementById("slider-quality").value}%`;
    document.getElementById("val-latency-weight").innerText = `${document.getElementById("slider-latency").value}%`;
}

async function savePolicies() {
    const cost_priority_weight = parseInt(document.getElementById("slider-cost").value);
    const quality_priority_weight = parseInt(document.getElementById("slider-quality").value);
    const latency_priority_weight = parseInt(document.getElementById("slider-latency").value);
    const auto_route_enabled = document.getElementById("toggle-autoroute").checked;

    try {
        await fetch("/api/v1/policies", {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ cost_priority_weight, quality_priority_weight, latency_priority_weight, auto_route_enabled, aggressive_optimization: false })
        });
        alert("Governance Policy settings updated!");
    } catch (err) {
        console.error("Policy update error:", err);
    }
}

// Fetch API Keys
async function fetchApiKeys() {
    try {
        const res = await fetch("/api/v1/api_keys");
        if (!res.ok) return;
        const keys = await res.json();
        const tbody = document.getElementById("apikeys-table-body");

        tbody.innerHTML = keys.map(k => `
            <tr class="hover:bg-slate-900/40">
                <td class="py-3.5 px-4 font-bold text-white">${k.name}</td>
                <td class="py-3.5 px-4 font-mono text-xs text-indigo-300">${k.key_value}</td>
                <td class="py-3.5 px-4 text-slate-400">${k.application}</td>
                <td class="py-3.5 px-4 text-slate-400">${k.created_at}</td>
                <td class="py-3.5 px-4"><span class="badge badge-emerald">active</span></td>
            </tr>
        `).join("");
    } catch (err) {
        console.error("Error fetching API keys:", err);
    }
}

async function createNewApiKey() {
    const name = prompt("Enter a name for the new API Key:", "Production Copilot Key");
    if (!name) return;
    try {
        await fetch(`/api/v1/api_keys?name=${encodeURIComponent(name)}`, { method: "POST" });
        fetchApiKeys();
    } catch (err) {
        console.error("Error creating key:", err);
    }
}

// Fetch Telemetry Audit Logs
async function fetchTelemetryLogs() {
    try {
        const res = await fetch("/api/v1/telemetry?limit=50");
        if (!res.ok) return;
        const logs = await res.json();
        const tbody = document.getElementById("telemetry-table-body");

        tbody.innerHTML = logs.map(r => `
            <tr class="hover:bg-slate-900/40">
                <td class="py-3.5 px-4 font-mono text-xs text-slate-400">${r.request_id}</td>
                <td class="py-3.5 px-4 text-xs text-slate-400">${r.timestamp.replace('T', ' ').substring(0, 19)}</td>
                <td class="py-3.5 px-4 font-medium text-white">${r.department}</td>
                <td class="py-3.5 px-4 font-mono text-xs text-slate-400">${r.requested_model}</td>
                <td class="py-3.5 px-4 font-mono text-xs text-indigo-300 font-bold">${r.model_used}</td>
                <td class="py-3.5 px-4"><span class="badge ${r.complexity === 'Simple' ? 'badge-emerald' : 'badge-amber'}">${r.complexity}</span></td>
                <td class="py-3.5 px-4 font-mono font-bold text-white">$${r.cost_usd.toFixed(6)}</td>
                <td class="py-3.5 px-4 font-mono font-bold ${r.savings_usd > 0 ? 'text-emerald-400' : 'text-slate-500'}">$${r.savings_usd.toFixed(6)}</td>
                <td class="py-3.5 px-4 font-mono text-xs text-slate-400">${r.latency_ms} ms</td>
            </tr>
        `).join("");
    } catch (err) {
        console.error("Error fetching telemetry logs:", err);
    }
}
