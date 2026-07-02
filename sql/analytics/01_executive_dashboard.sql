/*=========================================================
 AI FINOPS EXECUTIVE DASHBOARD
 Author : Rushda Prakash
=========================================================*/

----------------------------------------------------------
-- KPI 1 : Total AI Requests
----------------------------------------------------------

SELECT
COUNT(*) AS total_requests
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 2 : Total AI Spend
----------------------------------------------------------

SELECT
ROUND(SUM(cost_usd),6) AS total_ai_spend_usd
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 3 : Potential Savings
----------------------------------------------------------

SELECT
COALESCE(
ROUND(SUM(estimated_savings_usd),6),
0
) AS potential_savings_usd
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 4 : Average Cost Per Request
----------------------------------------------------------

SELECT
ROUND(AVG(cost_usd),8) AS average_cost_per_request
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 5 : Average User Rating
----------------------------------------------------------

SELECT
ROUND(AVG(user_rating),2) AS average_user_rating
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 6 : Average Latency
----------------------------------------------------------

SELECT
ROUND(AVG(latency_ms),2) AS average_latency_ms
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 7 : Total Prompt Tokens
----------------------------------------------------------

SELECT
SUM(prompt_tokens) AS total_prompt_tokens
FROM fact_ai_usage;

----------------------------------------------------------
-- KPI 8 : Total Completion Tokens
----------------------------------------------------------

SELECT
SUM(completion_tokens) AS total_completion_tokens
FROM fact_ai_usage;

----------------------------------------------------------
-- Executive Insight 1
-- AI Spend by Department
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS avg_rating,

ROUND(AVG(f.latency_ms),2) AS avg_latency

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Executive Insight 2
-- AI Spend by Region
----------------------------------------------------------

SELECT

r.region,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS avg_rating

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id=r.region_id

GROUP BY r.region

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Executive Insight 3
-- AI Spend by Model
----------------------------------------------------------

SELECT

m.model_used,

m.provider,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS avg_rating,

ROUND(AVG(f.latency_ms),2) AS avg_latency

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY
m.model_used,
m.provider

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Executive Insight 4
-- Monthly AI Spend Trend
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

ROUND(SUM(cost_usd),6) AS monthly_spend,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY
DATE_TRUNC('month',timestamp)

ORDER BY month;

----------------------------------------------------------
-- Executive Insight 5
-- Monthly Token Consumption
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

SUM(prompt_tokens) AS prompt_tokens,

SUM(completion_tokens) AS completion_tokens

FROM fact_ai_usage

GROUP BY
DATE_TRUNC('month',timestamp)

ORDER BY month;

----------------------------------------------------------
-- Executive Insight 6
-- Complexity Distribution
----------------------------------------------------------

SELECT

estimated_complexity,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS spend,

ROUND(AVG(user_rating),2) AS avg_rating

FROM fact_ai_usage

GROUP BY estimated_complexity

ORDER BY spend DESC;

----------------------------------------------------------
-- Executive Insight 7
-- Top 10 Most Expensive Requests
----------------------------------------------------------

SELECT

request_id,

timestamp,

cost_usd,

prompt_tokens,

completion_tokens,

estimated_complexity

FROM fact_ai_usage

ORDER BY cost_usd DESC

LIMIT 10;