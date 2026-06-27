import pandas as pd
import random

# =====================================================
# FILES
# =====================================================

INPUT = "../data/processed/step4_tokens.csv"
PRICING = "../data/processed/model_pricing.xlsx"
OUTPUT = "../data/processed/step5_costs.csv"

# =====================================================
# LOAD
# =====================================================

df = pd.read_csv(INPUT)

pricing = pd.read_excel(PRICING)

pricing = pricing.set_index(
    "model_name"
).to_dict("index")

# =====================================================
# BASE LATENCY
# =====================================================

BASE_LATENCY = {

    "gpt-4o":1100,

    "claude-opus":1700,

    "claude-haiku":450,

    "gemini-flash":550

}

# =====================================================
# RESULTS
# =====================================================

latencies=[]
ratings=[]

input_costs=[]
output_costs=[]
total_costs=[]

# =====================================================
# PROCESS
# =====================================================

for _,row in df.iterrows():

    model=row["model_used"]

    prompt=row["prompt_tokens"]

    completion=row["completion_tokens"]

    retry=row["retry_count"]

    error=row["error_flag"]

    # -----------------------------------

    base=BASE_LATENCY.get(model,900)

    latency=(
        base
        +(prompt*0.75)
        +(completion*0.55)
        +(retry*450)
        +random.randint(-120,120)
    )

    latency=max(250,int(latency))

    latencies.append(latency)

    # -----------------------------------

    input_price=pricing[model]["input_cost_per_million"]

    output_price=pricing[model]["output_cost_per_million"]

    input_cost=(
        prompt/1000000
    )*input_price

    output_cost=(
        completion/1000000
    )*output_price

    total=input_cost+output_cost

    input_costs.append(round(input_cost,6))
    output_costs.append(round(output_cost,6))
    total_costs.append(round(total,6))

    # -----------------------------------

    rating=5

    if latency>2200:
        rating-=1

    if retry>0:
        rating-=1

    if error:
        rating-=2

    if prompt>1000:
        rating-=1

    rating=max(1,min(5,rating))

    ratings.append(rating)

# =====================================================
# SAVE
# =====================================================

df["latency_ms"]=latencies

df["input_cost_usd"]=input_costs

df["output_cost_usd"]=output_costs

df["cost_usd"]=total_costs

df["user_rating"]=ratings

df.to_csv(
    OUTPUT,
    index=False
)

print("="*60)
print("COST ENGINE COMPLETE")
print("="*60)

print(df[[
    "model_used",
    "cost_usd",
    "latency_ms",
    "user_rating"
]].head())

print()

print(df["cost_usd"].describe())

print()

print(df["latency_ms"].describe())

print()

print(f"Saved to {OUTPUT}")