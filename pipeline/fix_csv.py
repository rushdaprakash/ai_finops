import pandas as pd

# Read the tab-separated file
df = pd.read_csv("../data/processed/ai_usage_logs.csv", sep="\t")

# Save it back as a real comma-separated CSV
df.to_csv("../data/processed/ai_usage_logs.csv", index=False)

print("✅ CSV fixed successfully!")