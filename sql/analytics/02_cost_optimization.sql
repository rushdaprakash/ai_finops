/*=========================================================
 AI FINOPS COST OPTIMIZATION REPORT
 Author : Rushda Prakash
=========================================================*/

----------------------------------------------------------
-- Business Question 1
-- Which department spends the most on AI?
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS total_requests,

ROUND(AVG(f.cost_usd),8) AS avg_request_cost

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 2
-- Which region has the highest AI spending?
----------------------------------------------------------

SELECT

r.region,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id=r.region_id

GROUP BY r.region

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 3
-- Which AI model costs the most?
----------------------------------------------------------

SELECT

m.model_used,

m.provider,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests,

ROUND(AVG(f.cost_usd),8) AS avg_request_cost

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY
m.model_used,
m.provider

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 4
-- Which feature consumes the highest budget?
----------------------------------------------------------

SELECT

d.feature_type,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.feature_type

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 5
-- Which task type is the most expensive?
----------------------------------------------------------

SELECT

d.task_type,

ROUND(SUM(f.cost_usd),6) AS total_spend,

COUNT(*) AS requests,

ROUND(AVG(f.cost_usd),8) AS avg_cost

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.task_type

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 6
-- Cost by Complexity Level
----------------------------------------------------------

SELECT

estimated_complexity,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS total_spend,

ROUND(AVG(cost_usd),8) AS avg_cost

FROM fact_ai_usage

GROUP BY estimated_complexity

ORDER BY total_spend DESC;

----------------------------------------------------------
-- Business Question 7
-- Which departments have the highest potential savings?
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(f.estimated_savings_usd),6) AS savings,

COUNT(*) AS optimization_candidates

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY savings DESC;

----------------------------------------------------------
-- Business Question 8
-- High Cost Requests
----------------------------------------------------------

SELECT

request_id,

timestamp,

cost_usd,

prompt_tokens,

completion_tokens,

estimated_complexity,

recommendations

FROM fact_ai_usage

ORDER BY cost_usd DESC

LIMIT 25;

----------------------------------------------------------
-- Business Question 9
-- Which departments have poor cost efficiency?
----------------------------------------------------------

SELECT

d.department,

ROUND(AVG(f.cost_usd),8) AS avg_cost,

ROUND(AVG(f.user_rating),2) AS avg_rating,

ROUND(
AVG(f.cost_usd)/
NULLIF(AVG(f.user_rating),0),
8
) AS cost_per_rating

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY cost_per_rating DESC;

----------------------------------------------------------
-- Business Question 10
-- Annual AI Spend Projection
----------------------------------------------------------

SELECT

ROUND(
SUM(cost_usd)*365,
2
) AS projected_annual_spend

FROM fact_ai_usage;

----------------------------------------------------------
-- Business Question 11
-- Monthly Spend by Model
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

m.model_used,

ROUND(SUM(f.cost_usd),6) AS spend

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY

DATE_TRUNC('month',timestamp),
m.model_used

ORDER BY

month,
spend DESC;

----------------------------------------------------------
-- Business Question 12
-- Top Optimization Opportunities
----------------------------------------------------------

SELECT

request_id,

estimated_complexity,

cost_usd,

estimated_savings_usd,

recommendations

FROM fact_ai_usage

WHERE estimated_savings_usd > 0

ORDER BY estimated_savings_usd DESC

LIMIT 20;