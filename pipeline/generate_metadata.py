import pandas as pd
import random
import uuid
from datetime import datetime, timedelta

# ======================================================
# FILES
# ======================================================

INPUT = "../data/processed/step2_business.csv"
OUTPUT = "../data/processed/step3_metadata.csv"

df = pd.read_csv(INPUT)

# ======================================================
# CONFIGURATION
# ======================================================

random.seed(42)

REGIONS = [
    "North America",
    "Europe",
    "Asia-Pacific",
    "South America"
]

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 6, 30)

# ======================================================
# MODEL SELECTION
# ======================================================

MODEL_WEIGHTS = {

    "Simple": {
        "models": [
            "claude-haiku",
            "gemini-flash",
            "gpt-4o"
        ],
        "weights": [60, 30, 10]
    },

    "Medium": {
        "models": [
            "gpt-4o",
            "gemini-flash",
            "claude-haiku"
        ],
        "weights": [45, 35, 20]
    },

    "Complex": {
        "models": [
            "gpt-4o",
            "claude-opus"
        ],
        "weights": [65, 35]
    }

}

# ======================================================
# FUNCTIONS
# ======================================================

def random_timestamp():

    delta = END_DATE - START_DATE

    seconds = random.randint(
        0,
        int(delta.total_seconds())
    )

    return START_DATE + timedelta(seconds=seconds)


def choose_model(complexity):

    if complexity not in MODEL_WEIGHTS:
        complexity = "Medium"

    config = MODEL_WEIGHTS[complexity]

    return random.choices(
        config["models"],
        weights=config["weights"],
        k=1
    )[0]


def generate_retry(error):

    if error:
        return random.choice([1,2,3])

    return random.choices(
        [0,1],
        weights=[90,10]
    )[0]

# ======================================================
# GENERATE COLUMNS
# ======================================================

request_ids = []
timestamps = []
session_ids = []
user_ids = []
regions = []
models = []
errors = []
retries = []

for i,row in df.iterrows():

    request_ids.append(
        f"REQ{i+1:07d}"
    )

    timestamps.append(
        random_timestamp()
    )

    session_ids.append(
        f"SES{random.randint(10000,99999)}"
    )

    user_ids.append(
        f"EMP{random.randint(1000,9999)}"
    )

    regions.append(
        random.choice(REGIONS)
    )

    model = choose_model(
        row["estimated_complexity"]
    )

    models.append(model)

    error = random.choices(
        [False,True],
        weights=[97,3],
        k=1
    )[0]

    errors.append(error)

    retries.append(
        generate_retry(error)
    )

# ======================================================
# APPEND
# ======================================================

df.insert(0,"request_id",request_ids)

df["timestamp"] = timestamps

df["session_id"] = session_ids

df["user_id"] = user_ids

df["region"] = regions

df["model_used"] = models

df["retry_count"] = retries

df["error_flag"] = errors

# ======================================================
# SAVE
# ======================================================

df.to_csv(
    OUTPUT,
    index=False
)

print("="*60)
print("METADATA GENERATED")
print("="*60)

print(df[[
    "request_id",
    "department",
    "model_used",
    "estimated_complexity",
    "retry_count",
    "error_flag"
]].head())

print()

print(df["model_used"].value_counts())

print()

print(f"Saved to {OUTPUT}")