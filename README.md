# ⚡ Enterprise AI Cost Optimization & Governance Platform (AI FinOps Gateway)

> **An API-driven AI FinOps Gateway and Governance Platform that inspects incoming LLM prompts in real-time, estimates token-level costs, dynamically routes requests to cost-efficient models (e.g. GPT-4o → Claude Haiku), enforces departmental budgets, and tracks automated savings.**

---

## 📖 Table of Contents
1. [Overview & Problem Statement](#-overview--problem-statement)
2. [System Architecture](#-system-architecture)
3. [Deep-Dive Feature Breakdown & User Guide](#-deep-dive-feature-breakdown--user-guide)
   - [Feature 1: Active AI Request Gateway](#feature-1-active-ai-request-gateway)
   - [Feature 2: Live AI Gateway Sandbox UI](#feature-2-live-ai-gateway-sandbox-ui)
   - [Feature 3: Smart Model Router & Decision Engine](#feature-3-smart-model-router--decision-engine)
   - [Feature 4: Governance Policies & Weight Settings](#feature-4-governance-policies--weight-settings)
   - [Feature 5: Department Budgets & Governance Alerts](#feature-5-department-budgets--governance-alerts)
   - [Feature 6: Applications & API Key Management](#feature-6-applications--api-key-management)
   - [Feature 7: Executive Dashboard Analytics & Audit Log](#feature-7-executive-dashboard-analytics--audit-log)
   - [Feature 8: Dual Data Engine (Live API + Dolly 15K Warehouse)](#feature-8-dual-data-engine-live-api--dolly-15k-warehouse)
4. [Project Structure](#-project-structure)
5. [Installation & Getting Started](#-installation--getting-started)
6. [API Reference & Code Examples](#-api-reference--code-examples)
7. [Testing & Quality Verification](#-testing--quality-verification)
8. [Author & Portfolio Summary](#-author--portfolio-summary)

---

## 📌 Overview & Problem Statement

As organizations rapidly integrate Large Language Models (LLMs) into internal products, AI operational spend has become one of the fastest-growing technology expenses. Developer teams frequently route simple, routine instructions (*e.g., writing a short email or summarizing text*) to premium models like `GPT-4o` or `Claude Opus` without visibility into token costs or latency.

### The Solution: Active Gateway Governance
Instead of passively reporting historical spending in a post-hoc BI dashboard, this platform acts as an **Active AI Gateway** positioned between enterprise applications and LLM providers.

When an application sends an LLM prompt:
1. The Gateway inspects prompt complexity and counts tokens using `tiktoken` (`cl100k_base`).
2. It evaluates company governance policies and department monthly budget status.
3. If a simple prompt is requesting an expensive model, the **Smart Router** automatically reroutes the request to a cost-effective alternative (*e.g., Claude Haiku or Gemini Flash*).
4. The system calculates exact input/output costs, records **74% to 92% instant dollar savings**, and logs real-time telemetry into a PostgreSQL data warehouse.

---

## 🏗️ System Architecture

```
                       ENTERPRISE AI APPLICATIONS
          (Customer Support Bot, HR Assistant, Code Assistant)
                                 │
                                 ▼
                    AI FinOps Gateway (FastAPI)
                POST /api/v1/generate | /api/v1/analyze
                                 │
         ┌───────────────────────┼───────────────────────┐
         ▼                       ▼                       ▼
  Complexity Engine        Policy Engine           Budget Engine
  (Simple/Med/Complex)   (Cost/Quality/Latency)   (Department Limits)
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 ▼
                       Smart Model Router
             (Dynamic Rerouting: GPT-4o → Haiku)
                                 │
                 ┌───────────────┴───────────────┐
                 ▼                               ▼
           LLM Provider                  Telemetry Logger
        (OpenAI / Claude / Gemini)     (Real-time Fact Storage)
                 │                               │
                 └───────────────┬───────────────┘
                                 ▼
                Modern SaaS Web Application UI
         (Live Sandbox, Budgets, Policies, KPIs, Audit Logs)
```

---

## 🛠️ Deep-Dive Feature Breakdown & User Guide

### Feature 1: Active AI Request Gateway
* **What it does**: Intercepts LLM prompt requests via REST API (`POST /api/v1/generate`).
* **How it works**:
  - The `complexity_engine` checks text word count and technical keyword heuristics (*e.g. SQL, async, Docker, architecture*) to categorize instructions into **Simple**, **Medium**, or **Complex**.
  - The `pricing_engine` calculates exact prompt and completion token counts via OpenAI's `tiktoken` library and evaluates pricing per million tokens across all providers.
* **How to use**: Call the `/api/v1/generate` API endpoint directly from any Python, JavaScript, or cURL client.

---

### Feature 2: Live AI Gateway Sandbox UI
* **What it does**: Provides a visual testing workspace for developers and FinOps managers.
* **How to use**:
  1. Open the web dashboard (`http://localhost:8000`) and click **AI Gateway Sandbox** on the sidebar.
  2. Type a user instruction in the text area or click one of the preset buttons (*Simple Leave Request Email, Complex SQL Query Refactor, Legal NDA Review*).
  3. Select a requested model (*e.g. GPT-4o*) and initiating department (*e.g. Engineering*).
  4. Click **Run & Optimize Request**.
  5. The output panel instantly displays:
     - **Complexity Badge** (*Simple, Medium, Complex*)
     - **Routing Decision** (*e.g. Auto-routed from GPT-4o to Claude Haiku*)
     - **Actual Cost vs. Dollar Savings** (*e.g. Saved $0.000415 / 92.2%*)
     - **Simulated LLM Response Text**

---

### Feature 3: Smart Model Router & Decision Engine
* **What it does**: Executes dynamic model selection based on cost-efficiency matrices.
* **Routing Logic Matrix**:
  | Prompt Complexity | Requested Model | Rerouted Target Model | Typical Cost Reduction |
  | :--- | :--- | :--- | :---: |
  | **Simple** (<12 words, routine) | `gpt-4o` | `claude-haiku` | **~90%** |
  | **Simple** (<12 words, routine) | `claude-opus` | `claude-haiku` | **~97%** |
  | **Medium** (20–50 words) | `claude-opus` | `gpt-4o` | **~75%** |
  | **Complex** (Technical / Code) | `gpt-4o` | `gpt-4o` (Unchanged) | **0% (Quality Preserved)** |

---

### Feature 4: Governance Policies & Weight Settings
* **What it does**: Gives administrators control over optimization aggressive levels.
* **Configurable Sliders**:
  - **Cost Optimization Weight (0-100%)**: Higher values aggressively optimize simple & medium prompts.
  - **Response Quality Target Weight (0-100%)**: Higher values protect premium models for code & architecture queries.
  - **Latency Weight (0-100%)**: Prioritizes low-latency models for fast response applications.
  - **Automated Rerouting Toggle**: Enable/disable automatic model switching globally.
* **How to use**: Navigate to **Routing Policies** on the sidebar, adjust sliders, and click **Save Policy Configuration**.

---

### Feature 5: Department Budgets & Governance Alerts
* **What it does**: Implements departmental monthly budget limits (*Engineering, Marketing, Customer Support, Finance, Legal, HR, General*).
* **Alert Status Levels**:
  - `Normal` (< 80% budget consumed)
  - `Warning` (≥ 80% alert threshold reached)
  - `Exceeded` (≥ 100% monthly budget reached)
* **Automatic Enforcement**: When a department reaches `Warning` or `Exceeded` status, the gateway automatically activates aggressive cost routing for all incoming requests from that department.
* **How to use**: View budget progress meters under **Budgets & Alerts** in the dashboard.

---

### Feature 6: Applications & API Key Management
* **What it does**: Provides a SaaS API key system associating every request with an enterprise application (*e.g. Customer Support Bot, HR Assistant, Code Assistant*).
* **How to use**: Click **Apps & API Keys** on the sidebar to generate new API keys (`sk_live_...`) or review key statuses.

---

### Feature 7: Executive Dashboard Analytics & Audit Log
* **What it does**: Displays high-impact executive metrics and historical request audit logs.
* **Key Metrics**:
  - **Total Spend ($)**: Total operational cost across all processed requests.
  - **Automated Savings ($)**: Total cumulative dollars saved via gateway model rerouting.
  - **Optimization Rate (%)**: Percentage of requests automatically rerouted.
  - **Total Requests**: Total processed instruction volume.
* **Visual Charts**: Interactive Chart.js graphs for **Monthly Spend & Savings Trends** and **Department Spend Distribution**.
* **Telemetry Audit Log**: Searchable table displaying `Request ID`, `Timestamp`, `Department`, `Requested Model`, `Routed Model`, `Complexity`, `Cost ($)`, `Savings ($)`, and `Latency (ms)`.

---

### Feature 8: Dual Data Engine (Live API + Dolly 15K Warehouse)
* **What it does**: Blends real-time live API request telemetry with historical warehouse data.
* **Why it matters**: Out-of-the-box, the dashboard is pre-populated with **14,779 historical request records** derived from the Databricks Dolly 15K dataset stored in [`data/warehouse/fact_ai_usage.csv`](file:///d:/ai_finops/data/warehouse/fact_ai_usage.csv). When live requests are made via `/api/v1/generate`, they are seamlessly merged into the database and executive KPIs update dynamically.

---

## 📂 Project Structure

```
ai_finops/
├── app/                           # FastAPI Gateway Backend
│   ├── api/
│   │   └── v1/
│   │       └── endpoints.py       # REST API Endpoints (/generate, /analyze, /kpis, /budgets)
│   ├── services/
│   │   ├── complexity_engine.py   # Text Complexity Classifier
│   │   ├── pricing_engine.py      # Tiktoken Tokenizer & Cost Calculation
│   │   ├── policy_engine.py       # Governance Policy Evaluator
│   │   ├── router_engine.py       # Smart Model Router & Decision Logic
│   │   ├── telemetry_service.py   # Real-Time DB Fact Logger & Spend Tracker
│   │   └── demo_service.py        # Dolly 15K Warehouse Data Loader
│   ├── config.py                  # Model Pricing Matrix & Global Settings
│   ├── db.py                      # SQLAlchemy Database Session Manager
│   ├── models.py                  # ORM Table Definitions (AIRequest, Budget, Policy, ApiKey)
│   ├── schemas.py                 # Pydantic Request/Response Models
│   └── main.py                    # FastAPI Application Entrypoint & Static Server
│
├── dashboard/                     # SaaS Web Application Frontend
│   ├── index.html                 # Sidebar Navigation Dashboard Interface
│   ├── css/
│   │   └── style.css              # Custom Tailwind Glassmorphism Styling
│   └── js/
│       └── app.js                 # SPA Navigation, REST Client & Chart.js Controllers
│
├── data/                          # Data Storage & Databricks Dolly 15K Warehouse
│   ├── raw/                       # Raw Databricks Dolly 15K JSONL
│   ├── processed/                 # Staged ETL Pipeline CSV Outputs
│   └── warehouse/                 # Star Schema CSVs (fact_ai_usage, dim_department, etc.)
│
├── pipeline/                      # Data Ingestion & ETL Scripts
│   ├── process_dolly.py           # JSONL to Cleaned Prompt CSV
│   ├── classify_buisness.py       # Department & Task Classifier
│   ├── generate_metadata.py       # Synthetic Telemetry Metadata Generator
│   ├── calculate_tokens.py        # Token Counter Script
│   ├── calculate_costs.py         # Cost & Latency Modeling
│   └── recommendations.py         # Rule-based Recommendation Engine
│
├── sql/                           # PostgreSQL Schema & Analytical Views
│   ├── schema.sql                 # DDL Table Schemas & Foreign Keys
│   ├── 08_views.sql               # Semantic SQL Views
│   └── analytics/                 # 7 Modular Analytical SQL Query Files
│
├── test_gateway.py                # System Integration Test Suite
├── requirements.txt               # Dependencies
└── README.md                      # Comprehensive Project Documentation
```

---

## 💻 Installation & Getting Started

### 1. Prerequisites
- Python 3.10+ installed.
- (Optional) PostgreSQL installed (defaults to SQLite if PostgreSQL is not configured).

### 2. Clone Repository & Setup Virtual Environment

```bash
git clone https://github.com/rushdaprakash/ai_finops.git
cd ai_finops

# Create and activate virtual environment
python -m venv venv
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run System Integration Tests

```bash
python test_gateway.py
```

### 5. Launch the AI FinOps Gateway Server

```bash
python -m uvicorn app.main:app --reload --port 8000
```

### 6. Access Platform Interfaces
- **SaaS Web Dashboard & Sandbox**: Open `http://localhost:8000` in your web browser.
- **Swagger Interactive API Documentation**: Open `http://localhost:8000/docs`.

---

## 📡 API Reference & Code Examples

### `POST /api/v1/generate`
Main Gateway Endpoint. Receives LLM instruction, evaluates policy & budget, reroutes model if beneficial, and records telemetry.

#### Example Python Request:
```python
import requests

payload = {
    "prompt": "Write a short email asking my manager for leave tomorrow.",
    "preferred_model": "gpt-4o",
    "department": "Engineering"
}

response = requests.post("http://localhost:8000/api/v1/generate", json=payload)
print(response.json())
```

#### Example Response JSON:
```json
{
  "request_id": "REQ20250826184510AB12",
  "timestamp": "2025-08-26T18:45:10",
  "prompt": "Write a short email asking my manager for leave tomorrow.",
  "response": "[Simulated Response from claude-haiku (Anthropic)]: Request processed successfully.",
  "optimization": {
    "optimization_applied": true,
    "requested_model": "gpt-4o",
    "selected_model": "claude-haiku",
    "provider": "Anthropic",
    "estimated_complexity": "Simple",
    "prompt_tokens": 14,
    "completion_tokens": 40,
    "requested_cost_usd": 0.00067,
    "actual_cost_usd": 0.0000535,
    "estimated_savings_usd": 0.0006165,
    "savings_percentage": 92.01,
    "latency_ms": 472,
    "recommendation": "Auto-routed from gpt-4o to claude-haiku (Simple complexity)"
  }
}
```

---

## ✅ Testing & Quality Verification

The system includes automated integration tests ([`test_gateway.py`](file:///d:/ai_finops/test_gateway.py)) that verify:
1. **Complexity Heuristics**: Ensures short routine prompts are classified as `Simple` and complex code queries are identified as `Medium`/`Complex`.
2. **Pricing Engine**: Validates exact token calculations and USD costs.
3. **Smart Router Decisions**: Confirms `GPT-4o` requests for simple prompts are rerouted to `Claude Haiku` with >90% savings.
4. **Data Warehouse Ingestion**: Verifies that historical Dolly 15K data is correctly loaded.

Run the test suite at any time:
```bash
python test_gateway.py
```

---

## 👤 Author & Portfolio Summary

**Rushda Prakash**  
*Final Year B.Tech Student | Data Engineering | Business Intelligence | AI Analytics*

- **Skills Demonstrated**: Python, FastAPI, PostgreSQL, SQLite, Data Warehousing, Star Schema Design, Tiktoken Tokenization, LLM Cost Optimization, Business Intelligence, JavaScript, TailwindCSS, Git.
- **Project Purpose**: Designed to demonstrate how AI usage logs and LLM prompt telemetry can be transformed into an active, enterprise-grade AI Cost Optimization & Governance Platform.
