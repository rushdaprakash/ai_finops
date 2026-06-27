import json
import pandas as pd

INPUT_FILE = "../raw_data/databricks-dolly-15k.jsonl"

OUTPUT_FILE = "../processed_data/step1_dolly.csv"

records = []

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    for line in file:
        records.append(json.loads(line))

df = pd.DataFrame(records)

# Remove duplicate prompts
df = df.drop_duplicates(subset=["instruction"])

# Remove missing instructions
df = df.dropna(subset=["instruction"])

# Strip whitespace
df["instruction"] = df["instruction"].str.strip()
df["context"] = df["context"].fillna("").str.strip()
df["response"] = df["response"].fillna("").str.strip()

print(df.head())

df.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved {len(df)} rows.")