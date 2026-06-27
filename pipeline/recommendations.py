import pandas as pd

# =====================================================
# FILES
# =====================================================

INPUT = "../data/processed/step5_costs.csv"
OUTPUT = "../data/processed/step6_recommendations.csv"

df = pd.read_csv(INPUT)

# =====================================================
# RECOMMENDATION ENGINE
# =====================================================

recommendations = []
recommendation_type = []
priority = []
estimated_savings = []

for _, row in df.iterrows():

    model = row["model_used"]
    complexity = row["estimated_complexity"]
    latency = row["latency_ms"]
    retry = row["retry_count"]
    rating = row["user_rating"]
    cost = row["cost_usd"]

    recommendation = "No Action Needed"
    rec_type = "None"
    rec_priority = "Low"
    savings = 0.0

    # --------------------------------------------------
    # MODEL OPTIMIZATION
    # --------------------------------------------------

    if model == "gpt-4o" and complexity == "Simple":

        recommendation = "Switch to Claude Haiku"

        rec_type = "Model Optimization"

        rec_priority = "High"

        savings = cost * 0.75

    elif model == "claude-opus" and complexity != "Complex":

        recommendation = "Switch to GPT-4o"

        rec_type = "Model Optimization"

        rec_priority = "High"

        savings = cost * 0.40

    # --------------------------------------------------
    # LATENCY
    # --------------------------------------------------

    elif latency > 2200:

        recommendation = "Use Faster Model"

        rec_type = "Performance"

        rec_priority = "Medium"

        savings = cost * 0.20

    # --------------------------------------------------
    # RETRIES
    # --------------------------------------------------

    elif retry >= 2:

        recommendation = "Improve Prompt Engineering"

        rec_type = "Prompt Engineering"

        rec_priority = "Medium"

        savings = cost * 0.15

    # --------------------------------------------------
    # LOW RATING
    # --------------------------------------------------

    elif rating <= 2:

        recommendation = "Investigate Response Quality"

        rec_type = "Quality"

        rec_priority = "High"

        savings = 0

    # --------------------------------------------------
    # LONG PROMPTS
    # --------------------------------------------------

    elif row["prompt_tokens"] > 800:

        recommendation = "Reduce Prompt Length"

        rec_type = "Prompt Optimization"

        rec_priority = "Low"

        savings = cost * 0.10

    recommendations.append(recommendation)

    recommendation_type.append(rec_type)

    priority.append(rec_priority)

    estimated_savings.append(round(savings,6))

# =====================================================
# SAVE
# =====================================================

df["recommendations"] = recommendations
df["recommendation_type"] = recommendation_type
df["priority"] = priority
df["estimated_savings_usd"] = estimated_savings

df.to_csv(
    OUTPUT,
    index=False
)

print("="*60)
print("RECOMMENDATION ENGINE COMPLETE")
print("="*60)

print(df[[
    "model_used",
    "estimated_complexity",
    "recommendations",
    "priority",
    "estimated_savings_usd"
]].head())

print()

print(df["recommendations"].value_counts())

print()

print(f"Saved to {OUTPUT}")