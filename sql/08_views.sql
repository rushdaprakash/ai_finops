/*=========================================================
 AI FINOPS SEMANTIC LAYER
 Author : Rushda Prakash

 Purpose:
 Create reusable business views for Power BI
=========================================================*/


----------------------------------------------------------
-- Clean Existing Views
----------------------------------------------------------

DROP VIEW IF EXISTS vw_executive_summary;
DROP VIEW IF EXISTS vw_department_performance;
DROP VIEW IF EXISTS vw_model_performance;
DROP VIEW IF EXISTS vw_operational_metrics;
DROP VIEW IF EXISTS vw_recommendation_summary;



----------------------------------------------------------
-- Executive Summary View
----------------------------------------------------------

CREATE VIEW vw_executive_summary AS

SELECT

COUNT(*) AS total_requests,

ROUND(SUM(cost_usd),6) AS total_spend,

ROUND(AVG(cost_usd),8) AS average_request_cost,

ROUND(AVG(user_rating),2) AS average_rating,

ROUND(AVG(latency_ms),2) AS average_latency,

ROUND(SUM(COALESCE(estimated_savings_usd,0)),6)
AS potential_savings

FROM fact_ai_usage;



----------------------------------------------------------
-- Department Performance View
----------------------------------------------------------

CREATE VIEW vw_department_performance AS

SELECT

d.department,

COUNT(*) AS total_requests,

ROUND(SUM(f.cost_usd),6) AS total_spend,

ROUND(AVG(f.user_rating),2) AS average_rating,

ROUND(AVG(f.latency_ms),2) AS average_latency,

ROUND(AVG(f.retry_count),2) AS average_retries,

ROUND(
SUM(COALESCE(f.estimated_savings_usd,0))
,6)
AS potential_savings

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department;



----------------------------------------------------------
-- Model Performance View
----------------------------------------------------------

CREATE VIEW vw_model_performance AS

SELECT

m.model_used,

m.provider,

COUNT(*) AS requests,

ROUND(SUM(f.cost_usd),6) AS total_cost,

ROUND(AVG(f.cost_usd),8) AS average_cost,

ROUND(AVG(f.user_rating),2) AS average_rating,

ROUND(AVG(f.latency_ms),2) AS average_latency,

ROUND(
AVG(f.prompt_tokens+f.completion_tokens)
,2)
AS average_tokens

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY

m.model_used,
m.provider;



----------------------------------------------------------
-- Operational Metrics View
----------------------------------------------------------

CREATE VIEW vw_operational_metrics AS

SELECT

DATE(timestamp) AS usage_date,

COUNT(*) AS requests,

ROUND(AVG(latency_ms),2) AS average_latency,

ROUND(AVG(cost_usd),8) AS average_cost,

ROUND(AVG(user_rating),2) AS average_rating,

SUM(retry_count) AS total_retries,

SUM(
CASE

WHEN error_flag = TRUE

THEN 1

ELSE 0

END

) AS total_errors

FROM fact_ai_usage

GROUP BY DATE(timestamp);



----------------------------------------------------------
-- Recommendation Summary View
----------------------------------------------------------

CREATE VIEW vw_recommendation_summary AS

SELECT

recommendations,

COUNT(*) AS recommendation_count,

ROUND(SUM(cost_usd),6) AS current_cost,

ROUND(
SUM(COALESCE(estimated_savings_usd,0))
,6)
AS estimated_savings,

ROUND(AVG(user_rating),2) AS average_rating,

ROUND(AVG(latency_ms),2) AS average_latency

FROM fact_ai_usage

GROUP BY recommendations;



----------------------------------------------------------
-- Region Summary View
----------------------------------------------------------

CREATE VIEW vw_region_summary AS

SELECT

r.region,

COUNT(*) AS requests,

ROUND(SUM(f.cost_usd),6) AS total_spend,

ROUND(AVG(f.user_rating),2) AS average_rating,

ROUND(AVG(f.latency_ms),2) AS average_latency

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id=r.region_id

GROUP BY r.region;



----------------------------------------------------------
-- Complexity Summary View
----------------------------------------------------------

CREATE VIEW vw_complexity_summary AS

SELECT

estimated_complexity,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS total_spend,

ROUND(AVG(cost_usd),8) AS average_cost,

ROUND(AVG(latency_ms),2) AS average_latency,

ROUND(AVG(user_rating),2) AS average_rating

FROM fact_ai_usage

GROUP BY estimated_complexity;



----------------------------------------------------------
-- Monthly Trend View
----------------------------------------------------------

CREATE VIEW vw_monthly_trend AS

SELECT

DATE_TRUNC('month',timestamp) AS month,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS total_spend,

ROUND(AVG(latency_ms),2) AS average_latency,

ROUND(
SUM(COALESCE(estimated_savings_usd,0))
,6)
AS potential_savings

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp);