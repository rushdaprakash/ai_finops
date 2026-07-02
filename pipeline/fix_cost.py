import pandas as pd

INPUT = "../data/processed/step6_recommendations.csv"
OUTPUT = "../data/processed/ai_usage_logs.csv"

df = pd.read_csv(INPUT)

pricing = {
    "gpt-4o": {
        "input": 5.00,
        "output": 15.00
    },
    "claude-opus": {
        "input": 15.00,
        "output": 75.00
    },
    "claude-haiku": {
        "input": 0.25,
        "output": 1.25
    },
    "gemini-flash": {
        "input": 0.35,
        "output": 1.05
    }
}

input_costs = []
output_costs = []
total_costs = []

for _, row in df.iterrows():

    model = row["model_used"]

    input_tokens = row["prompt_tokens"]

    output_tokens = row["completion_tokens"]

    price = pricing.get(model)

    input_cost = (input_tokens / 1_000_000) * price["input"]

    output_cost = (output_tokens / 1_000_000) * price["output"]

    total_cost = input_cost + output_cost

    input_costs.append(round(input_cost, 8))
    output_costs.append(round(output_cost, 8))
    total_costs.append(round(total_cost, 8))

df["input_cost_usd"] = input_costs
df["output_cost_usd"] = output_costs
df["cost_usd"] = total_costs

df.to_csv(OUTPUT, index=False)

print("=" * 60)
print("FINAL DATASET CREATED")
print("=" * 60)

print(df.shape)

print()

print(df[
    [
        "model_used",
        "prompt_tokens",
        "completion_tokens",
        "input_cost_usd",
        "output_cost_usd",
        "cost_usd"
    ]
].head())