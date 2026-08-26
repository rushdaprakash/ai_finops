import pandas as pd
import psycopg2

# ======================================
# DATABASE CONNECTION
# ======================================

conn = psycopg2.connect(
    host="localhost",
    database="aifinops",
    user="postgres",
    password="Rushda01!"
)

cursor = conn.cursor()

cursor.execute("SELECT current_database(), current_schema();")
print(cursor.fetchone())

cursor.execute("""
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public';
""")

print(cursor.fetchall())

# ======================================
# LOAD CSV FILES
# ======================================

department = pd.read_csv("../data/warehouse/dim_department.csv")
region = pd.read_csv("../data/warehouse/dim_region.csv")
model = pd.read_csv("../data/warehouse/dim_model.csv")
fact = pd.read_csv("../data/warehouse/fact_ai_usage.csv")

print("CSV files loaded successfully!")

# ======================================
# INSERT DEPARTMENTS
# ======================================

for _, row in department.iterrows():
    cursor.execute("""
        INSERT INTO public.dim_department
        VALUES (%s,%s,%s,%s)
    """,
    tuple(row)
    )

print("Departments inserted")

# ======================================
# INSERT REGIONS
# ======================================

for _, row in region.iterrows():
    cursor.execute("""
        INSERT INTO dim_region
        VALUES (%s,%s)
    """,
    tuple(row)
    )

print("Regions inserted")

# ======================================
# INSERT MODELS
# ======================================

for _, row in model.iterrows():
    cursor.execute("""
        INSERT INTO dim_model
        VALUES (%s,%s,%s,%s,%s)
    """,
    tuple(row)
    )

print("Models inserted")

# ======================================
# INSERT FACT TABLE
# ======================================

for _, row in fact.iterrows():

    cursor.execute("""
        INSERT INTO fact_ai_usage
        VALUES (
        %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
        %s,%s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    tuple(row)
    )

print("Fact table inserted")

conn.commit()

cursor.close()
conn.close()

print("="*50)
print("DATABASE LOADED SUCCESSFULLY")
print("="*50)