import pandas as pd
import random
import uuid
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

INPUT = "../processed_data/step1_dolly.csv"

OUTPUT = "../processed_data/step2_metadata.csv"


df = pd.read_csv(INPUT)

# -------------------------
# Configuration
# -------------------------

regions = [
    "North America",
    "Europe",
    "Asia-Pacific",
    "South America"
]

department_keywords = {

    "Engineering":[
        "python","java","code","program",
        "algorithm","sql","database",
        "api","bug","debug","software"
    ],

    "Marketing":[
        "blog","marketing","campaign",
        "advertisement","social media",
        "email","brand","product"
    ],

    "Legal":[
        "contract","legal","compliance",
        "law","nda","agreement"
    ],

    "Finance":[
        "budget","invoice","finance",
        "revenue","profit","expense"
    ],

    "HR":[
        "resume","interview",
        "employee","hiring",
        "recruitment","candidate"
    ]
}

feature_map = {
    "Engineering":"Code Assistant",
    "Marketing":"Content Generator",
    "Legal":"Legal Assistant",
    "Finance":"Financial Assistant",
    "HR":"HR Assistant",
    "Customer Support":"Support Assistant"
}

task_map = {

    "Engineering":"Code Generation",

    "Marketing":"Content Creation",

    "Legal":"Document Review",

    "Finance":"Financial Analysis",

    "HR":"Recruitment",

    "Customer Support":"Customer Query"
}

models = [
    "gpt-4o",
    "gpt-4o-mini",
    "claude-3-opus",
    "claude-3-haiku",
    "gemini-1.5-flash"
]

start_date = datetime(2025,1,1)

# -------------------------
# Functions
# -------------------------

def assign_department(text):

    text = text.lower()

    for department, words in department_keywords.items():

        for word in words:

            if word in text:

                return department

    return "Customer Support"

def choose_model(department):

    if department=="Engineering":

        return random.choices(

            models,

            weights=[40,20,15,10,15]

        )[0]

    elif department=="Marketing":

        return random.choices(

            models,

            weights=[20,30,10,20,20]

        )[0]

    else:

        return random.choice(models)

def complexity(prompt):

    words = len(prompt.split())

    if words<10:

        return "Simple"

    elif words<25:

        return "Medium"

    else:

        return "Complex"

# -------------------------
# Generate Columns
# -------------------------

request_ids=[]
timestamps=[]
session_ids=[]
user_ids=[]
departments=[]
feature_types=[]
task_types=[]
regions_list=[]
models_used=[]
retry=[]
errors=[]
complexities=[]

for i,row in df.iterrows():

    prompt=row["instruction"]

    dep=assign_department(prompt)

    request_ids.append(f"REQ{i+1:06d}")

    session_ids.append(f"SES{random.randint(1,2500):05d}")

    user_ids.append(f"EMP{random.randint(1000,1999)}")

    timestamp=start_date+timedelta(

        minutes=random.randint(0,250000)

    )

    timestamps.append(timestamp)

    departments.append(dep)

    feature_types.append(feature_map[dep])

    task_types.append(task_map[dep])

    regions_list.append(random.choice(regions))

    models_used.append(choose_model(dep))

    retry.append(random.choices(

        [0,1,2],

        weights=[80,15,5]

    )[0])

    errors.append(random.choices(

        [False,True],

        weights=[96,4]

    )[0])

    complexities.append(complexity(prompt))

df["request_id"]=request_ids
df["timestamp"]=timestamps
df["session_id"]=session_ids
df["user_id"]=user_ids
df["department"]=departments
df["region"]=regions_list
df["feature_type"]=feature_types
df["task_type"]=task_types
df["model_used"]=models_used
df["retry_count"]=retry
df["error_flag"]=errors
df["estimated_complexity"]=complexities

columns=[
'request_id',
'timestamp',
'session_id',
'user_id',
'department',
'region',
'feature_type',
'task_type',
'model_used',
'instruction',
'context',
'response',
'retry_count',
'error_flag',
'estimated_complexity'
]

df=df[columns]

df.to_csv(OUTPUT,index=False)

print(df.head())