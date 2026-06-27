import pandas as pd
from pathlib import Path

# =====================================================
# FILES
# =====================================================

INPUT = "../data/processed/step6_recommendations.csv"

REPORT = "../docs/validation_report.md"

# =====================================================
# LOAD
# =====================================================

df = pd.read_csv(INPUT)

# =====================================================
# VALIDATION
# =====================================================

report = []

report.append("# Enterprise AI FinOps Dataset Validation Report\n")

report.append("## Dataset Overview\n")

report.append(f"- Total Rows: {len(df)}")
report.append(f"- Total Columns: {len(df.columns)}")

report.append("")

# -----------------------------------------------------

missing = df.isnull().sum().sum()

report.append("## Missing Values")

report.append(f"- Missing Cells: {missing}")

report.append("")

# -----------------------------------------------------

duplicates = df["request_id"].duplicated().sum()

report.append("## Duplicate Request IDs")

report.append(f"- Duplicate IDs: {duplicates}")

report.append("")

# -----------------------------------------------------

duplicate_sessions = df["session_id"].duplicated().sum()

report.append("## Duplicate Sessions")

report.append(f"- Duplicate Sessions: {duplicate_sessions}")

report.append("")

# -----------------------------------------------------

invalid_rating = len(
    df[
        (df["user_rating"] < 1) |
        (df["user_rating"] > 5)
    ]
)

report.append("## Ratings")

report.append(f"- Invalid Ratings: {invalid_rating}")

report.append("")

# -----------------------------------------------------

negative_cost = len(

    df[
        df["cost_usd"] < 0
    ]

)

report.append("## Cost")

report.append(f"- Negative Costs: {negative_cost}")

report.append("")

# -----------------------------------------------------

negative_tokens = len(

    df[
        (df["prompt_tokens"] < 0) |
        (df["completion_tokens"] < 0)
    ]

)

report.append("## Token Validation")

report.append(f"- Invalid Token Counts: {negative_tokens}")

report.append("")

# -----------------------------------------------------

negative_latency = len(

    df[
        df["latency_ms"] <= 0
    ]

)

report.append("## Latency")

report.append(f"- Invalid Latencies: {negative_latency}")

report.append("")

# -----------------------------------------------------

invalid_retry = len(

    df[
        df["retry_count"] < 0
    ]

)

report.append("## Retry Counts")

report.append(f"- Invalid Retry Counts: {invalid_retry}")

report.append("")

# =====================================================
# SUMMARY STATS
# =====================================================

report.append("## Summary Statistics")

report.append(f"- Average Cost: ${df['cost_usd'].mean():.6f}")

report.append(f"- Average Latency: {df['latency_ms'].mean():.2f} ms")

report.append(f"- Average Rating: {df['user_rating'].mean():.2f}")

report.append(f"- Average Prompt Tokens: {df['prompt_tokens'].mean():.2f}")

report.append(f"- Average Completion Tokens: {df['completion_tokens'].mean():.2f}")

report.append("")

# =====================================================
# MODEL USAGE
# =====================================================

report.append("## Model Usage")

for model, count in df["model_used"].value_counts().items():

    report.append(f"- {model}: {count}")

report.append("")

# =====================================================
# DEPARTMENT DISTRIBUTION
# =====================================================

report.append("## Department Distribution")

for dept, count in df["department"].value_counts().items():

    report.append(f"- {dept}: {count}")

report.append("")

# =====================================================
# SAVINGS
# =====================================================

report.append("## Potential Savings")

report.append(
    f"- Estimated Savings: ${df['estimated_savings_usd'].sum():.2f}"
)

report.append("")

# =====================================================
# FINAL STATUS
# =====================================================

errors = (
    missing +
    duplicates +
    invalid_rating +
    negative_cost +
    negative_tokens +
    negative_latency +
    invalid_retry
)

if errors == 0:

    report.append("# Validation Status")

    report.append("✅ PASS")

else:

    report.append("# Validation Status")

    report.append("❌ FAIL")

# =====================================================
# SAVE
# =====================================================

Path("../docs").mkdir(exist_ok=True)

with open(REPORT,"w",encoding="utf-8") as f:

    f.write("\n".join(report))

print("="*60)

print("VALIDATION COMPLETE")

print("="*60)

print(f"Report saved to {REPORT}")