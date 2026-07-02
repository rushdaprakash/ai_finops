import pandas as pd
from pathlib import Path

# =====================================================
# FILE PATHS
# =====================================================

INPUT = "../data/processed/ai_usage_logs.csv"
OUTPUT_DIR = "../data/warehouse"

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(INPUT)
print(df.shape)
print(df.head())

# Remove accidental spaces from column names
df.columns = df.columns.str.strip()

print("\nLoaded Dataset Successfully!")
print(df.columns.tolist())

# =====================================================
# VALIDATE REQUIRED COLUMNS
# =====================================================

required_columns = [
    "department",
    "feature_type",
    "task_type",
    "region",
    "model_used"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    raise Exception(f"Missing Columns: {missing}")

# =====================================================
# DIMENSION - DEPARTMENT
# =====================================================

dim_department = (
    df[
        ["department", "feature_type", "task_type"]
    ]
    .drop_duplicates()
    .sort_values("department")
    .reset_index(drop=True)
)

dim_department.insert(
    0,
    "department_id",
    range(1, len(dim_department) + 1)
)

df = df.merge(
    dim_department,
    on=["department", "feature_type", "task_type"],
    how="left"
)

# =====================================================
# DIMENSION - REGION
# =====================================================

dim_region = (
    df[["region"]]
    .drop_duplicates()
    .sort_values("region")
    .reset_index(drop=True)
)

dim_region.insert(
    0,
    "region_id",
    range(1, len(dim_region) + 1)
)

df = df.merge(
    dim_region,
    on="region",
    how="left"
)

# =====================================================
# DIMENSION - MODEL
# =====================================================

dim_model = (
    df[["model_used"]]
    .drop_duplicates()
    .sort_values("model_used")
    .reset_index(drop=True)
)

dim_model.insert(
    0,
    "model_id",
    range(1, len(dim_model) + 1)
)

provider_map = {
    "gpt-4o": "OpenAI",
    "claude-opus": "Anthropic",
    "claude-haiku": "Anthropic",
    "gemini-flash": "Google"
}

input_price_map = {
    "gpt-4o": 5.00,
    "claude-opus": 15.00,
    "claude-haiku": 0.25,
    "gemini-flash": 0.35
}

output_price_map = {
    "gpt-4o": 15.00,
    "claude-opus": 75.00,
    "claude-haiku": 1.25,
    "gemini-flash": 1.05
}

dim_model["provider"] = dim_model["model_used"].map(provider_map)
dim_model["input_cost_per_million"] = dim_model["model_used"].map(input_price_map)
dim_model["output_cost_per_million"] = dim_model["model_used"].map(output_price_map)

df = df.merge(
    dim_model[["model_id", "model_used"]],
    on="model_used",
    how="left"
)

# =====================================================
# FACT TABLE
# =====================================================

fact = df[
    [
        "request_id",
        "timestamp",
        "session_id",
        "user_id",
        "department_id",
        "region_id",
        "model_id",
        "prompt_tokens",
        "completion_tokens",
        "latency_ms",
        "user_rating",
        "retry_count",
        "error_flag",
        "cost_usd",
        "input_cost_usd",
        "output_cost_usd",
        "estimated_complexity",
        "recommendations",
        "estimated_savings_usd"
    ]
]

# =====================================================
# EXPORT
# =====================================================

dim_department.to_csv(
    f"{OUTPUT_DIR}/dim_department.csv",
    index=False
)

dim_region.to_csv(
    f"{OUTPUT_DIR}/dim_region.csv",
    index=False
)

dim_model.to_csv(
    f"{OUTPUT_DIR}/dim_model.csv",
    index=False
)

fact.to_csv(
    f"{OUTPUT_DIR}/fact_ai_usage.csv",
    index=False
)

# =====================================================
# SUMMARY
# =====================================================

print("\n" + "=" * 60)
print("STAR SCHEMA CREATED SUCCESSFULLY")
print("=" * 60)

print(f"Departments : {len(dim_department)}")
print(f"Regions     : {len(dim_region)}")
print(f"Models      : {len(dim_model)}")
print(f"Fact Rows   : {len(fact)}")

print("\nWarehouse files saved to:")
print(OUTPUT_DIR)