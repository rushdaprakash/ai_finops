-- ===========================================
-- AI FINOPS ANALYTICS DATABASE SCHEMA
-- ===========================================

DROP TABLE IF EXISTS fact_ai_usage;
DROP TABLE IF EXISTS dim_department;
DROP TABLE IF EXISTS dim_region;
DROP TABLE IF EXISTS dim_model;

-- ===========================================
-- Department Dimension
-- ===========================================

CREATE TABLE dim_department(

    department_id INT PRIMARY KEY,

    department VARCHAR(50),

    feature_type VARCHAR(100),

    task_type VARCHAR(100)

);

-- ===========================================
-- Region Dimension
-- ===========================================

CREATE TABLE dim_region(

    region_id INT PRIMARY KEY,

    region VARCHAR(50)

);

-- ===========================================
-- Model Dimension
-- ===========================================

CREATE TABLE dim_model(

    model_id INT PRIMARY KEY,

    model_used VARCHAR(50),

    provider VARCHAR(50),

    input_cost_per_million NUMERIC(10,4),

    output_cost_per_million NUMERIC(10,4)

);

-- ===========================================
-- Fact Table
-- ===========================================

CREATE TABLE fact_ai_usage(

    request_id VARCHAR(25) PRIMARY KEY,

    timestamp TIMESTAMP,

    session_id VARCHAR(30),

    user_id VARCHAR(30),

    department_id INT,

    region_id INT,

    model_id INT,

    prompt_tokens INT,

    completion_tokens INT,

    latency_ms INT,

    user_rating INT,

    retry_count INT,

    error_flag BOOLEAN,

    cost_usd NUMERIC(12,8),

    input_cost_usd NUMERIC(12,8),

    output_cost_usd NUMERIC(12,8),

    estimated_complexity VARCHAR(25),

    recommendations TEXT,

    estimated_savings_usd NUMERIC(12,8),

    FOREIGN KEY (department_id)
        REFERENCES dim_department(department_id),

    FOREIGN KEY (region_id)
        REFERENCES dim_region(region_id),

    FOREIGN KEY (model_id)
        REFERENCES dim_model(model_id)

);