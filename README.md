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

# Project Architecture

```text
Raw Dolly Dataset (.jsonl)
          │
          ▼
Process & Clean Data
          │
          ▼
Business Classification Engine
          │
          ▼
Enterprise Metadata Generator
          │
          ▼
Token Calculation Engine
          │
          ▼
Cost Simulation Engine
          │
          ▼
Recommendation Engine
          │
          ▼
Dataset Validation
          │
          ▼
Enterprise AI Usage Dataset
          │
          ▼
PostgreSQL Data Warehouse
          │
          ▼
SQL Analytics
          │
          ▼
Power BI Executive Dashboard
```

---

# Current Project Status

## Completed

### Data Processing

* Reads the Databricks Dolly 15K dataset
* Removes duplicate records
* Cleans text fields
* Exports structured intermediate datasets

---

### Business Classification Engine

Automatically identifies:

* Department
* Feature Type
* Task Type
* Estimated Task Complexity

using rule-based NLP and keyword classification.

---

### Enterprise Metadata Generation

Generates realistic enterprise metadata including:

* Request IDs
* Session IDs
* Employee IDs
* Regions
* Timestamps
* AI Model Selection
* Retry Counts
* Error Flags

---

### Token Analytics

Uses the OpenAI tokenizer (`tiktoken`) to calculate:

* Prompt Tokens
* Completion Tokens

instead of generating random token counts.

---

### AI Cost Engine

Calculates:

* Input Token Cost
* Output Token Cost
* Total Request Cost
* Estimated Latency
* User Satisfaction Rating

using model pricing and operational heuristics.

---

### Recommendation Engine

Generates actionable recommendations such as:

* Switch to cheaper models
* Optimize prompt engineering
* Reduce prompt length
* Improve response quality
* Investigate latency issues

Each recommendation also estimates potential cost savings.

---

### Dataset Validation

Validates:

* Missing values
* Duplicate identifiers
* Invalid ratings
* Invalid token counts
* Invalid costs
* Invalid latency values

before the data enters the analytics pipeline.

---

# Current Pipeline

```
Databricks Dolly 15K
        │
        ▼
step1_dolly.csv
        │
        ▼
step2_business.csv
        │
        ▼
step3_metadata.csv
        │
        ▼
step4_tokens.csv
        │
        ▼
step5_costs.csv
        │
        ▼
step6_recommendations.csv
        │
        ▼
Validation Report
```

---

# Repository Structure

```
AI_FINOPS/

data/
│
├── raw/
│      databricks-dolly-15k.jsonl
│
└── processed/

pipeline/

dashboard/

sql/

docs/

notebooks/

README.md

requirements.txt
```

---

# Technologies Used

## Programming

* Python 3.12
* Pandas
* NumPy

---

## Data Engineering

* JSONL Processing
* ETL Pipeline
* Synthetic Enterprise Data Generation

---

## NLP

* tiktoken
* Rule-Based Text Classification

---

## Data Storage

* PostgreSQL *(Upcoming)*

---

## Business Intelligence

* Power BI *(Upcoming)*

---

## SQL

* PostgreSQL
* Window Functions
* Common Table Expressions (Upcoming)

---

# Why Databricks Dolly?

Instead of generating completely synthetic prompts using libraries such as Faker, this project begins with the Databricks Dolly 15K instruction dataset.

Using real instruction-response pairs provides:

* More realistic enterprise prompts
* Natural language diversity
* Authentic token distributions
* Better simulation of employee interactions with AI systems

Enterprise metadata, operational telemetry, and financial metrics are then systematically derived through rule-based enrichment.

---

# Why Not Use Real Enterprise Logs?

Enterprise AI usage logs contain sensitive information including:

* Internal company prompts
* Customer data
* Proprietary workflows
* Confidential business operations

These datasets are generally unavailable to the public.

This project reconstructs enterprise telemetry while preserving realistic operational behavior.

---

# Planned Features

## Database Layer

* PostgreSQL Warehouse
* Relational Schema
* Optimized Indexing

---

## Analytics Layer

* Department Cost Analysis
* Model Utilization
* Token Consumption
* Latency Analysis
* Cost Forecasting
* Recommendation Analytics

---

## SQL

* 30+ Analytical SQL Queries
* Views
* Window Functions
* CTEs
* Ranking
* Time-Series Analysis

---

## Dashboard

Executive Dashboard including:

* Total AI Spend
* Department-wise Spending
* Model Utilization
* Token Consumption
* AI Cost Forecast
* Optimization Opportunities
* Estimated Savings

---

# Future Improvements

* ML-based business classification
* Real API telemetry integration
* Streaming analytics
* Anomaly detection
* Automated AI FinOps reporting
* Interactive Streamlit interface

---

# Disclaimer

This project is intended for educational and portfolio purposes.

The underlying prompts originate from the Databricks Dolly 15K dataset. Enterprise metadata, operational metrics, and financial analytics are synthetically generated to emulate realistic organizational AI usage while avoiding exposure of confidential enterprise data.
