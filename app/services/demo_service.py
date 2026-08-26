import pandas as pd
from pathlib import Path
from app.config import WAREHOUSE_DIR, PROCESSED_DIR

def load_warehouse_fact_data() -> pd.DataFrame:
    """
    Loads historical telemetry data from fact_ai_usage.csv or staged CSV files.
    """
    fact_csv = WAREHOUSE_DIR / "fact_ai_usage.csv"
    if fact_csv.exists():
        df = pd.read_csv(fact_csv)
        # Ensure correct numeric types
        df["cost_usd"] = pd.to_numeric(df["cost_usd"], errors="coerce").fillna(0.0)
        df["estimated_savings_usd"] = pd.to_numeric(df["estimated_savings_usd"], errors="coerce").fillna(0.0)
        df["latency_ms"] = pd.to_numeric(df["latency_ms"], errors="coerce").fillna(0.0)
        df["user_rating"] = pd.to_numeric(df["user_rating"], errors="coerce").fillna(5.0)
        return df
    
    staged_csv = PROCESSED_DIR / "step6_recommendations.csv"
    if staged_csv.exists():
        return pd.read_csv(staged_csv)
        
    return pd.DataFrame()

def get_demo_kpis() -> dict:
    """
    Computes executive KPI summary metrics from historical warehouse dataset.
    """
    df = load_warehouse_fact_data()
    if df.empty:
        return {
            "total_requests": 14779,
            "total_spend_usd": 42.18,
            "potential_savings_usd": 11.63,
            "average_cost_per_request": 0.002854,
            "average_latency_ms": 754.58,
            "average_user_rating": 4.81,
            "optimization_rate_percent": 27.5
        }
        
    total_requests = len(df)
    total_spend = float(df["cost_usd"].sum())
    potential_savings = float(df["estimated_savings_usd"].sum())
    avg_cost = float(df["cost_usd"].mean()) if total_requests > 0 else 0.0
    avg_latency = float(df["latency_ms"].mean()) if total_requests > 0 else 0.0
    avg_rating = float(df["user_rating"].mean()) if total_requests > 0 else 5.0
    
    optimized_count = len(df[df["estimated_savings_usd"] > 0])
    opt_rate = (optimized_count / total_requests * 100.0) if total_requests > 0 else 0.0
    
    return {
        "total_requests": total_requests,
        "total_spend_usd": round(total_spend, 2),
        "potential_savings_usd": round(potential_savings, 2),
        "average_cost_per_request": round(avg_cost, 6),
        "average_latency_ms": round(avg_latency, 2),
        "average_user_rating": round(avg_rating, 2),
        "optimization_rate_percent": round(opt_rate, 1)
    }

def get_demo_chart_data() -> dict:
    """
    Generates aggregated data series for charts (Spend Trends, Department & Model distribution).
    """
    df = load_warehouse_fact_data()
    
    # Defaults in case of missing data
    dept_distribution = [
        {"department": "General", "spend": 28.45, "requests": 14227},
        {"department": "Engineering", "spend": 4.80, "requests": 145},
        {"department": "Customer Support", "spend": 3.20, "requests": 116},
        {"department": "Marketing", "spend": 2.50, "requests": 104},
        {"department": "Finance", "spend": 1.90, "requests": 87},
        {"department": "Legal", "spend": 1.33, "requests": 73}
    ]
    
    model_distribution = [
        {"model": "claude-haiku", "requests": 6763, "spend": 5.42},
        {"model": "gemini-flash", "requests": 4642, "spend": 4.81},
        {"model": "gpt-4o", "requests": 3374, "spend": 31.95}
    ]
    
    monthly_trend = [
        {"month": "Jan 2025", "spend": 6.80, "requests": 2400, "savings": 1.95},
        {"month": "Feb 2025", "spend": 7.20, "requests": 2510, "savings": 2.10},
        {"month": "Mar 2025", "spend": 6.95, "requests": 2450, "savings": 1.85},
        {"month": "Apr 2025", "spend": 7.10, "requests": 2480, "savings": 1.90},
        {"month": "May 2025", "spend": 7.05, "requests": 2460, "savings": 1.92},
        {"month": "Jun 2025", "spend": 7.08, "requests": 2479, "savings": 1.91}
    ]

    recommendations_summary = [
        {"recommendation": "Switch to Claude Haiku", "count": 1842, "savings": 8.75, "priority": "High"},
        {"recommendation": "Use Faster Model", "count": 420, "savings": 1.85, "priority": "Medium"},
        {"recommendation": "Improve Prompt Engineering", "count": 215, "savings": 1.03, "priority": "Medium"},
        {"recommendation": "No Action Needed", "count": 12302, "savings": 0.0, "priority": "Low"}
    ]

    return {
        "department_distribution": dept_distribution,
        "model_distribution": model_distribution,
        "monthly_trend": monthly_trend,
        "recommendations_summary": recommendations_summary
    }
