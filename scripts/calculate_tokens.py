import pandas as pd
import tiktoken

# -----------------------------
# File Paths
# -----------------------------

INPUT = "../processed_data/step2_metadata.csv"
OUTPUT = "../processed_data/step3_tokens.csv"

# -----------------------------
# Load Data
# -----------------------------

df = pd.read_csv(INPUT)

# -----------------------------
# Load Tokenizer
# -----------------------------

# cl100k_base is used by GPT-4, GPT-4o, GPT-3.5 Turbo etc.
encoding = tiktoken.get_encoding("cl100k_base")

# -----------------------------
# Token Counter Function
# -----------------------------

def count_tokens(text):
    if pd.isna(text):
        return 0

    text = str(text)

    return len(encoding.encode(text))

# -----------------------------
# Calculate Tokens
# -----------------------------

print("Calculating prompt tokens...")

df["prompt_tokens"] = df["instruction"].apply(count_tokens)

print("Calculating completion tokens...")

df["completion_tokens"] = df["response"].apply(count_tokens)

# -----------------------------
# Remove Instruction/Response
# (Optional)
# -----------------------------

# Keep these commented for now.
# We may use them later for debugging.

# df.drop(columns=["instruction"], inplace=True)
# df.drop(columns=["response"], inplace=True)
# df.drop(columns=["context"], inplace=True)

# -----------------------------
# Save
# -----------------------------

df.to_csv(OUTPUT, index=False)

print("\nDone!")

print(df[[
    "prompt_tokens",
    "completion_tokens"
]].head())

print(f"\nSaved to {OUTPUT}")