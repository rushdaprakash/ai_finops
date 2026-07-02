/*=========================================================
 AI FINOPS USER BEHAVIOR REPORT
 Author : Rushda Prakash

 Purpose:
 Analyze enterprise AI adoption patterns,
 user behavior and workload characteristics.

=========================================================*/


----------------------------------------------------------
-- Business Question 1
-- Which departments use AI the most?
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS total_requests,

ROUND(
100.0 * COUNT(*) /
(SELECT COUNT(*) FROM fact_ai_usage)
,2) AS usage_percentage

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY total_requests DESC;



----------------------------------------------------------
-- Business Question 2
-- Which region generates the most AI requests?
----------------------------------------------------------

SELECT

r.region,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS average_rating

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id = r.region_id

GROUP BY r.region

ORDER BY requests DESC;



----------------------------------------------------------
-- Business Question 3
-- Most Frequently Used Features
----------------------------------------------------------

SELECT

d.feature_type,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS average_rating,

ROUND(AVG(f.cost_usd),8) AS average_cost

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.feature_type

ORDER BY requests DESC;



----------------------------------------------------------
-- Business Question 4
-- Most Common AI Tasks
----------------------------------------------------------

SELECT

d.task_type,

COUNT(*) AS requests,

ROUND(AVG(f.user_rating),2) AS average_rating,

ROUND(AVG(f.latency_ms),2) AS average_latency

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.task_type

ORDER BY requests DESC;



----------------------------------------------------------
-- Business Question 5
-- AI Usage by Hour of Day
----------------------------------------------------------

SELECT

EXTRACT(HOUR FROM timestamp) AS hour_of_day,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY hour_of_day

ORDER BY hour_of_day;



----------------------------------------------------------
-- Business Question 6
-- AI Usage by Day of Week
----------------------------------------------------------

SELECT

TO_CHAR(timestamp,'Day') AS day_name,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY day_name

ORDER BY requests DESC;



----------------------------------------------------------
-- Business Question 7
-- Monthly Growth of AI Adoption
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS spend

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

ORDER BY month;



----------------------------------------------------------
-- Business Question 8
-- Average Prompt Size by Department
----------------------------------------------------------

SELECT

d.department,

ROUND(AVG(prompt_tokens),2) AS avg_prompt_tokens,

ROUND(AVG(completion_tokens),2) AS avg_completion_tokens,

ROUND(
AVG(prompt_tokens + completion_tokens)
,2) AS avg_total_tokens

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY avg_total_tokens DESC;



----------------------------------------------------------
-- Business Question 9
-- Most Active Users
----------------------------------------------------------

SELECT

user_id,

COUNT(*) AS total_requests,

ROUND(SUM(cost_usd),6) AS total_spend,

ROUND(AVG(user_rating),2) AS average_rating

FROM fact_ai_usage

GROUP BY user_id

ORDER BY total_requests DESC

LIMIT 20;



----------------------------------------------------------
-- Business Question 10
-- Session Analysis
----------------------------------------------------------

SELECT

session_id,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS session_cost,

ROUND(AVG(latency_ms),2) AS average_latency

FROM fact_ai_usage

GROUP BY session_id

ORDER BY session_cost DESC

LIMIT 20;



----------------------------------------------------------
-- Business Question 11
-- Prompt Efficiency
--
-- Average Cost per Prompt Token
----------------------------------------------------------

SELECT

ROUND(
AVG(cost_usd / NULLIF(prompt_tokens,0))
,8)

AS average_cost_per_prompt_token

FROM fact_ai_usage;



----------------------------------------------------------
-- Business Question 12
-- User Satisfaction by Department
----------------------------------------------------------

SELECT

d.department,

ROUND(AVG(f.user_rating),2) AS average_rating,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY average_rating DESC;



----------------------------------------------------------
-- Business Question 13
-- User Satisfaction by Region
----------------------------------------------------------

SELECT

r.region,

ROUND(AVG(f.user_rating),2) AS average_rating,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id = r.region_id

GROUP BY r.region

ORDER BY average_rating DESC;



----------------------------------------------------------
-- Business Question 14
-- Complexity Distribution
----------------------------------------------------------

SELECT

estimated_complexity,

COUNT(*) AS requests,

ROUND(AVG(user_rating),2) AS average_rating,

ROUND(AVG(cost_usd),8) AS average_cost

FROM fact_ai_usage

GROUP BY estimated_complexity

ORDER BY requests DESC;



----------------------------------------------------------
-- Business Question 15
-- Enterprise AI Adoption Score
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS requests,

ROUND(AVG(user_rating),2) AS rating,

ROUND(AVG(cost_usd),8) AS avg_cost,

ROUND(

(
COUNT(*) * AVG(user_rating)
)

/

NULLIF(AVG(cost_usd),0)

,2)

AS adoption_score

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY adoption_score DESC;