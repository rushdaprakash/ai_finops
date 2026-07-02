/*=========================================================
 AI FINOPS DATA QUALITY REPORT
 Author : Rushda Prakash

 Purpose:
 Validate the integrity, completeness and quality
 of the AI FinOps Data Warehouse.

=========================================================*/


----------------------------------------------------------
-- Check 1
-- Total Fact Records
----------------------------------------------------------

SELECT

COUNT(*) AS total_fact_records

FROM fact_ai_usage;



----------------------------------------------------------
-- Check 2
-- Duplicate Request IDs
----------------------------------------------------------

SELECT

request_id,

COUNT(*) AS duplicate_count

FROM fact_ai_usage

GROUP BY request_id

HAVING COUNT(*) > 1;



----------------------------------------------------------
-- Check 3
-- NULL Foreign Keys
----------------------------------------------------------

SELECT

COUNT(*) AS missing_department

FROM fact_ai_usage

WHERE department_id IS NULL;



SELECT

COUNT(*) AS missing_region

FROM fact_ai_usage

WHERE region_id IS NULL;



SELECT

COUNT(*) AS missing_model

FROM fact_ai_usage

WHERE model_id IS NULL;



----------------------------------------------------------
-- Check 4
-- Invalid User Ratings
----------------------------------------------------------

SELECT *

FROM fact_ai_usage

WHERE user_rating < 1

OR user_rating > 5

OR user_rating IS NULL;



----------------------------------------------------------
-- Check 5
-- Negative Costs
----------------------------------------------------------

SELECT *

FROM fact_ai_usage

WHERE

cost_usd < 0

OR input_cost_usd < 0

OR output_cost_usd < 0;



----------------------------------------------------------
-- Check 6
-- Negative Tokens
----------------------------------------------------------

SELECT *

FROM fact_ai_usage

WHERE

prompt_tokens < 0

OR completion_tokens < 0;



----------------------------------------------------------
-- Check 7
-- Negative Latency
----------------------------------------------------------

SELECT *

FROM fact_ai_usage

WHERE latency_ms < 0;



----------------------------------------------------------
-- Check 8
-- Missing Recommendations
----------------------------------------------------------

SELECT

COUNT(*) AS missing_recommendations

FROM fact_ai_usage

WHERE

recommendations IS NULL

OR recommendations='';



----------------------------------------------------------
-- Check 9
-- Missing Complexity
----------------------------------------------------------

SELECT

COUNT(*) AS missing_complexity

FROM fact_ai_usage

WHERE estimated_complexity IS NULL;



----------------------------------------------------------
-- Check 10
-- Orphan Department Keys
----------------------------------------------------------

SELECT

COUNT(*) AS orphan_departments

FROM fact_ai_usage f

LEFT JOIN dim_department d

ON f.department_id=d.department_id

WHERE d.department_id IS NULL;



----------------------------------------------------------
-- Check 11
-- Orphan Region Keys
----------------------------------------------------------

SELECT

COUNT(*) AS orphan_regions

FROM fact_ai_usage f

LEFT JOIN dim_region r

ON f.region_id=r.region_id

WHERE r.region_id IS NULL;



----------------------------------------------------------
-- Check 12
-- Orphan Model Keys
----------------------------------------------------------

SELECT

COUNT(*) AS orphan_models

FROM fact_ai_usage f

LEFT JOIN dim_model m

ON f.model_id=m.model_id

WHERE m.model_id IS NULL;



----------------------------------------------------------
-- Check 13
-- Future Dates
----------------------------------------------------------

SELECT *

FROM fact_ai_usage

WHERE timestamp > CURRENT_TIMESTAMP;



----------------------------------------------------------
-- Check 14
-- Duplicate Sessions
----------------------------------------------------------

SELECT

session_id,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY session_id

ORDER BY requests DESC

LIMIT 20;



----------------------------------------------------------
-- Check 15
-- Summary Report
----------------------------------------------------------

SELECT

COUNT(*) AS total_requests,

COUNT(DISTINCT request_id) AS unique_requests,

COUNT(DISTINCT session_id) AS unique_sessions,

COUNT(DISTINCT user_id) AS unique_users,

ROUND(AVG(user_rating),2) AS average_rating,

ROUND(AVG(latency_ms),2) AS average_latency,

ROUND(SUM(cost_usd),6) AS total_cost,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),6)
AS potential_savings

FROM fact_ai_usage;