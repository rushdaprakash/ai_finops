# Enterprise AI FinOps Analytics Platform

> **A data engineering and business intelligence platform for analyzing, optimizing, and forecasting enterprise Generative AI operational costs.**

---

## Overview

As organizations increasingly integrate Large Language Models (LLMs) into their workflows, operational AI costs have become one of the fastest-growing technology expenses. Teams often deploy multiple models across departments without visibility into API usage, token consumption, latency, or cost efficiency.

This project aims to simulate an enterprise AI environment and build a complete analytics platform capable of monitoring AI usage, identifying cost optimization opportunities, and supporting executive decision-making.

Unlike traditional dashboard projects, this repository focuses on constructing a realistic AI telemetry dataset from publicly available instruction-following data, enriching it with enterprise operational metadata, and building a complete analytics pipeline before visualization.

---

## Problem Statement

Organizations using Generative AI frequently encounter several challenges:

* Lack of visibility into AI spending
* No understanding of which departments consume the most resources
* Difficulty identifying unnecessary usage of expensive models
* Limited insight into token consumption and latency
* Absence of recommendations for reducing AI operational costs

This project addresses these challenges by constructing a synthetic enterprise AI telemetry dataset and developing a FinOps analytics framework.

---

# Project Objectives

* Simulate realistic enterprise AI usage logs
* Calculate token-level operational costs
* Track latency and AI performance metrics
* Identify inefficient model usage
* Recommend cost optimization strategies
* Build executive dashboards for AI financial operations
* Demonstrate a complete data engineering and analytics workflow

---

# 🤖 AI FinOps Analytics Platform

An end-to-end AI FinOps analytics platform that simulates enterprise AI usage, builds a PostgreSQL data warehouse, performs advanced SQL analytics, and delivers business intelligence for monitoring AI cost, performance, and optimization opportunities.

---

## 📌 Project Overview

As organizations rapidly adopt Large Language Models (LLMs), understanding AI usage, operational performance, and associated costs becomes increasingly important.

This project demonstrates how AI usage logs can be transformed into a business-ready analytics platform through a complete data engineering and business intelligence pipeline.

The project simulates enterprise AI usage across multiple departments and regions, estimates token usage and inference costs, generates optimization recommendations, stores the processed data inside a PostgreSQL star-schema warehouse, and exposes business-ready semantic views for Power BI reporting.

---

## 🎯 Objectives

- Simulate enterprise AI usage using real prompt-response datasets
- Build a scalable ETL pipeline using Python
- Estimate token usage and inference costs
- Generate AI optimization recommendations
- Design a normalized PostgreSQL data warehouse
- Perform advanced business analytics using SQL
- Build executive dashboards in Power BI *(In Progress)*

---

# 🏗️ System Architecture

```
                  Databricks Dolly 15K
                           │
                           ▼
                  Python ETL Pipeline
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
 Metadata Generation   Token Estimation   Cost Engine
        │                  │                  │
        └──────────────────┼──────────────────┘
                           ▼
                Recommendation Engine
                           ▼
             PostgreSQL Data Warehouse
                           ▼
                  Star Schema Design
                           ▼
                Advanced SQL Analytics
                           ▼
                  Semantic SQL Views
                           ▼
               Power BI Dashboard (WIP)
```

---

# 📂 Project Structure

```
ai_finops/

├── data/
│   ├── raw/
│   ├── processed/
│   └── warehouse/
│
├── pipeline/
│
├── sql/
│   ├── analytics/
│   ├── schema.sql
│   ├── 08_views.sql
│   └── 09_data_quality_checks.sql
│
├── docs/
│
├── dashboard/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Tech Stack

### Programming

- Python
- SQL

### Data Processing

- Pandas
- NumPy

### Database

- PostgreSQL
- pgAdmin 4

### Analytics

- Advanced SQL
- Window Functions
- CTEs
- Ranking Functions

### Visualization

- Power BI *(In Progress)*

### Version Control

- Git
- GitHub

---

# 🔄 ETL Pipeline

The ETL pipeline consists of multiple modular stages.

| Stage | Description |
|--------|-------------|
| Process Dolly Dataset | Converts raw JSONL into structured CSV |
| Business Classification | Assigns departments, task types and feature categories |
| Metadata Generation | Creates request IDs, timestamps, users and sessions |
| Token Estimation | Estimates prompt and completion token usage |
| Cost Calculation | Computes AI inference costs |
| Recommendation Engine | Generates optimization recommendations |
| Warehouse Normalization | Creates star-schema dimension and fact tables |
| PostgreSQL Loader | Loads warehouse into PostgreSQL |

---

# 🗄️ Data Warehouse

The warehouse follows a **Star Schema**.

### Fact Table

- fact_ai_usage

### Dimension Tables

- dim_department
- dim_region
- dim_model

---

# 📊 Analytics Modules

The project contains business-focused SQL reports.

### Executive Analytics

- AI Spend
- Requests
- Token Consumption
- Monthly Trends

### Cost Optimization

- Department Spend
- Model Cost
- Optimization Opportunities
- Estimated Savings

### Operational Performance

- Latency Analysis
- Retry Analysis
- Error Rates
- Operational Health

### Model Intelligence

- Cost Efficiency
- ROI Score
- Rating per Dollar
- Model Comparison

### User Behavior

- Department Adoption
- Regional Usage
- Session Analytics
- Feature Usage

### Recommendation Analytics

- Optimization Candidates
- Savings Analysis
- Recommendation Distribution

### Advanced SQL

- Window Functions
- CTEs
- Ranking
- Running Totals
- Moving Average
- LAG / LEAD
- NTILE
- Correlated Subqueries

---

# 📈 Semantic Layer

Business-ready SQL views are created for Power BI.

- vw_executive_summary
- vw_department_performance
- vw_model_performance
- vw_operational_metrics
- vw_recommendation_summary
- vw_region_summary
- vw_complexity_summary
- vw_monthly_trend

---

# ✅ Data Quality Validation

The warehouse includes validation scripts for:

- Duplicate Requests
- Missing Foreign Keys
- Invalid Ratings
- Negative Costs
- Missing Recommendations
- Missing Complexity
- Orphan Records

---

# 🚀 Current Progress

| Module | Status |
|---------|--------|
| Dataset Processing | ✅ |
| ETL Pipeline | ✅ |
| Metadata Generation | ✅ |
| Token Estimation | ✅ |
| Cost Calculation | ✅ |
| Recommendation Engine | ✅ |
| PostgreSQL Warehouse | ✅ |
| Star Schema | ✅ |
| Advanced SQL Analytics | ✅ |
| Semantic Views | ✅ |
| Data Quality Validation | ✅ |
| Power BI Dashboard | 🚧 In Progress |

---

# 📌 Future Improvements

- Interactive Power BI Dashboard
- Executive KPI Monitoring
- AI Cost Forecasting
- Budget Alerts
- What-if Cost Simulation
- Model Migration Simulator
- Automated Monthly Reports

---

# 💼 Skills Demonstrated

- Data Engineering
- ETL Pipeline Development
- PostgreSQL
- Data Warehousing
- Star Schema Design
- SQL Analytics
- Advanced SQL
- Business Intelligence
- AI FinOps
- Data Quality Validation
- Git & GitHub

---

# 👤 Author

**Rushda Prakash**

Final Year B.Tech Student

Data Engineering | Business Intelligence | AI Analytics
