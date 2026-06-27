import pandas as pd
import tiktoken

# =====================================================
# FILES
# =====================================================

INPUT = "../data/processed/step3_metadata.csv"
OUTPUT = "../data/processed/step4_tokens.csv"

# =====================================================
# LOAD
# =====================================================

df = pd.read_csv(INPUT)

encoding = tiktoken.get_encoding("cl100k_base")

# =====================================================
# TOKEN FUNCTION
# =====================================================

def token_count(text):

    if pd.isna(text):
        return 0

    return len(
        encoding.encode(str(text))
    )

# =====================================================
# CALCULATE
# =====================================================

print("Calculating prompt tokens...")

df["prompt_tokens"] = df["instruction"].apply(token_count)

print("Calculating completion tokens...")

df["completion_tokens"] = df["response"].apply(token_count)

# =====================================================
# EXPORT
# =====================================================

df.to_csv(
    OUTPUT,
    index=False
)

print("="*60)
print("TOKEN CALCULATION COMPLETE")
print("="*60)

print(df[[
    "prompt_tokens",
    "completion_tokens"
]].head())

print()

print(df[[
    "prompt_tokens",
    "completion_tokens"
]].describe())

print()

print(f"Saved to {OUTPUT}")