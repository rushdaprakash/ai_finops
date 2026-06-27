import pandas as pd
import re

# ======================================================
# FILE PATHS
# ======================================================

INPUT = "../data/processed/step1_dolly.csv"
OUTPUT = "../data/processed/step2_business.csv"

# ======================================================
# LOAD DATA
# ======================================================

df = pd.read_csv(INPUT)

# ======================================================
# KEYWORD DEFINITIONS
# ======================================================

BUSINESS_RULES = {

    "Engineering": {

        "keywords": [
            "python","java","c++","code","coding",
            "sql","database","api","algorithm",
            "debug","software","program","javascript",
            "react","flask","django","bug","function"
        ],

        "feature":"Code Assistant",

        "task":"Software Development"

    },

    "Marketing": {

        "keywords":[
            "marketing","campaign","advertisement",
            "brand","social media","linkedin",
            "instagram","facebook","email",
            "blog","content","seo","copywriting"
        ],

        "feature":"Content Generator",

        "task":"Marketing Content"

    },

    "Legal": {

        "keywords":[
            "contract","agreement","nda",
            "legal","law","compliance",
            "policy","clause","terms"
        ],

        "feature":"Legal Assistant",

        "task":"Document Review"

    },

    "Finance": {

        "keywords":[
            "budget","invoice","finance",
            "profit","loss","expense",
            "revenue","balance","tax",
            "investment"
        ],

        "feature":"Financial Assistant",

        "task":"Financial Analysis"

    },

    "HR": {

        "keywords":[
            "resume","candidate","interview",
            "employee","hiring","recruitment",
            "onboarding","performance"
        ],

        "feature":"HR Assistant",

        "task":"Recruitment"

    },

    "Customer Support": {

        "keywords":[
            "customer","refund","support",
            "complaint","ticket","service",
            "issue","help","response"
        ],

        "feature":"Support Assistant",

        "task":"Customer Query"

    }

}

# ======================================================
# COMPLEXITY ESTIMATION
# ======================================================

def estimate_complexity(prompt):

    words = len(prompt.split())

    prompt = prompt.lower()

    if words < 12:
        return "Simple"

    if words < 30:
        return "Medium"

    difficult_words = [

        "optimize",
        "analyze",
        "architecture",
        "algorithm",
        "neural",
        "database",
        "distributed",
        "performance",
        "security",
        "contract",
        "financial",
        "regression"

    ]

    score = 0

    for word in difficult_words:

        if word in prompt:

            score += 1

    if score >= 2:
        return "Complex"

    return "Medium"

# ======================================================
# BUSINESS CLASSIFIER
# ======================================================

def classify(prompt):

    prompt_lower = prompt.lower()

    scores = {}

    for department,data in BUSINESS_RULES.items():

        score = 0

        for keyword in data["keywords"]:

            if re.search(r"\b"+re.escape(keyword)+r"\b",prompt_lower):

                score += 1

        scores[department] = score

    best = max(scores,key=scores.get)

    if scores[best] == 0:

        return (

            "General",

            "General Assistant",

            "General Task"

        )

    return (

        best,

        BUSINESS_RULES[best]["feature"],

        BUSINESS_RULES[best]["task"]

    )

# ======================================================
# APPLY CLASSIFICATION
# ======================================================

departments = []

features = []

tasks = []

complexities = []

for _,row in df.iterrows():

    prompt = str(row["instruction"])

    dep,feature,task = classify(prompt)

    departments.append(dep)

    features.append(feature)

    tasks.append(task)

    complexities.append(

        estimate_complexity(prompt)

    )

# ======================================================
# SAVE
# ======================================================

df["department"] = departments

df["feature_type"] = features

df["task_type"] = tasks

df["estimated_complexity"] = complexities

df.to_csv(

    OUTPUT,

    index=False

)

print("="*60)

print("BUSINESS CLASSIFICATION COMPLETE")

print("="*60)

print(df[[
    "instruction",
    "department",
    "feature_type",
    "task_type",
    "estimated_complexity"
]].head())

print()

print(df["department"].value_counts())

print()

print(f"Saved to {OUTPUT}")