import pandas as pd
import numpy as np
import random

# -----------------------------
# File Paths
# -----------------------------

INPUT = "../processed_data/step3_tokens.csv"
PRICING_FILE = "../processed_data/model_pricing.xlsx"
OUTPUT = "../processed_data/step4_costs.csv"

# -----------------------------
# Load Data
# -----------------------------

df = pd.read_csv(INPUT)

pricing = pd.read_excel(PRICING_FILE)

pricing_dict = pricing.set_index("model_name").to_dict("index")

# -----------------------------
# Base Latency (ms)
# -----------------------------

BASE_LATENCY = {
    "gpt-4o": 1100,
    "claude-opus": 1600,
    "claude-haiku": 450,
    "gemini-flash": 500,
    "gpt-4o-mini": 700
}

# -----------------------------
# Cost Calculation
# -----------------------------

input_costs = []
output_costs = []
total_costs = []

latencies = []

ratings = []

for _, row in df.iterrows():

    model = row["model_used"]

    prompt_tokens = row["prompt_tokens"]

    completion_tokens = row["completion_tokens"]

    retry = row["retry_count"]

    error = row["error_flag"]

    # -------------------------
    # Pricing
    # -------------------------

    if model in pricing_dict:

        input_price = pricing_dict[model]["input_cost_per_million"]

        output_price = pricing_dict[model]["output_cost_per_million"]

    else:

        input_price = 1

        output_price = 3

    input_cost = (prompt_tokens / 1_000_000) * input_price

    output_cost = (completion_tokens / 1_000_000) * output_price

    total_cost = input_cost + output_cost

    input_costs.append(round(input_cost, 6))

    output_costs.append(round(output_cost, 6))

    total_costs.append(round(total_cost, 6))

    # -------------------------
    # Latency Simulation
    # -------------------------

    base = BASE_LATENCY.get(model, 800)

    latency = (
        base
        + (prompt_tokens * 0.8)
        + (completion_tokens * 0.6)
        + (retry * 350)
        + random.randint(-80, 120)
    )

    latency = max(200, latency)

    latencies.append(int(latency))

    # -------------------------
    # User Rating
    # -------------------------

    rating = 5

    if latency > 2500:
        rating -= 1

    if retry > 0:
        rating -= 1

    if error:
        rating -= 2

    if prompt_tokens > 1200:
        rating -= 1

    rating = max(1, min(5, rating))

    ratings.append(rating)

# -----------------------------
# Save Columns
# -----------------------------

df["input_cost_usd"] = input_costs
df["output_cost_usd"] = output_costs
df["cost_usd"] = total_costs
df["latency_ms"] = latencies
df["user_rating"] = ratings

# -----------------------------
# Save
# -----------------------------

df.to_csv(OUTPUT, index=False)

print("Cost calculation completed!")

print()

print(df[[
    "model_used",
    "prompt_tokens",
    "completion_tokens",
    "cost_usd",
    "latency_ms",
    "user_rating"
]].head())

print()

print("Average Cost :", round(df["cost_usd"].mean(),6))
print("Average Latency :", round(df["latency_ms"].mean(),2))
print("Average Rating :", round(df["user_rating"].mean(),2))

print(f"\nSaved to {OUTPUT}")