/*=========================================================
 AI FINOPS OPERATIONAL PERFORMANCE REPORT
 Author : Rushda Prakash

 Purpose:
 Evaluate system performance, latency, reliability,
 and operational efficiency of enterprise AI usage.

=========================================================*/


----------------------------------------------------------
-- Business Question 1
-- Which department experiences the highest latency?
--
-- Business Value:
-- Identify departments suffering from slower AI responses.
----------------------------------------------------------

SELECT

d.department,

ROUND(AVG(f.latency_ms),2) AS avg_latency_ms,

MAX(f.latency_ms) AS max_latency_ms,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY avg_latency_ms DESC;



----------------------------------------------------------
-- Business Question 2
-- Which AI model is the slowest?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.latency_ms),2) AS avg_latency_ms,

MIN(f.latency_ms) AS fastest_response,

MAX(f.latency_ms) AS slowest_response,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY m.model_used

ORDER BY avg_latency_ms DESC;



----------------------------------------------------------
-- Business Question 3
-- Which region experiences the highest latency?
----------------------------------------------------------

SELECT

r.region,

ROUND(AVG(f.latency_ms),2) AS avg_latency_ms,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id=r.region_id

GROUP BY r.region

ORDER BY avg_latency_ms DESC;



----------------------------------------------------------
-- Business Question 4
-- Which departments experience the most retries?
----------------------------------------------------------

SELECT

d.department,

SUM(f.retry_count) AS total_retries,

ROUND(AVG(f.retry_count),2) AS avg_retries,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY total_retries DESC;



----------------------------------------------------------
-- Business Question 5
-- Which AI model generates the most retries?
----------------------------------------------------------

SELECT

m.model_used,

SUM(f.retry_count) AS total_retries,

ROUND(AVG(f.retry_count),2) AS avg_retries,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY m.model_used

ORDER BY total_retries DESC;



----------------------------------------------------------
-- Business Question 6
-- Error Rate by Department
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS requests,

SUM(
CASE
WHEN error_flag = TRUE THEN 1
ELSE 0
END
) AS total_errors,

ROUND(

100.0 *

SUM(
CASE
WHEN error_flag = TRUE THEN 1
ELSE 0
END
)

/

COUNT(*)

,2) AS error_percentage

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY error_percentage DESC;



----------------------------------------------------------
-- Business Question 7
-- Does Prompt Size Impact Latency?
----------------------------------------------------------

SELECT

estimated_complexity,

ROUND(AVG(prompt_tokens),2) AS avg_prompt_tokens,

ROUND(AVG(completion_tokens),2) AS avg_completion_tokens,

ROUND(AVG(latency_ms),2) AS avg_latency

FROM fact_ai_usage

GROUP BY estimated_complexity

ORDER BY avg_latency DESC;



----------------------------------------------------------
-- Business Question 8
-- Correlation Between Cost and Latency
----------------------------------------------------------

SELECT

ROUND(cost_usd,6) AS request_cost,

latency_ms,

estimated_complexity

FROM fact_ai_usage

ORDER BY request_cost DESC;



----------------------------------------------------------
-- Business Question 9
-- Highest Latency Requests
----------------------------------------------------------

SELECT

request_id,

timestamp,

latency_ms,

prompt_tokens,

completion_tokens,

cost_usd,

estimated_complexity,

recommendations

FROM fact_ai_usage

ORDER BY latency_ms DESC

LIMIT 20;



----------------------------------------------------------
-- Business Question 10
-- Latency vs User Rating
----------------------------------------------------------

SELECT

user_rating,

ROUND(AVG(latency_ms),2) AS avg_latency,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY user_rating

ORDER BY user_rating;



----------------------------------------------------------
-- Business Question 11
-- Average Tokens Processed Per Request
----------------------------------------------------------

SELECT

ROUND(
AVG(prompt_tokens + completion_tokens)
,2) AS avg_total_tokens

FROM fact_ai_usage;



----------------------------------------------------------
-- Business Question 12
-- Monthly Average Latency Trend
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

ROUND(AVG(latency_ms),2) AS avg_latency,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

ORDER BY month;



----------------------------------------------------------
-- Business Question 13
-- Operational Health Score
--
-- Lower latency + Higher rating + Fewer retries
----------------------------------------------------------

SELECT

d.department,

ROUND(AVG(f.user_rating),2) AS avg_rating,

ROUND(AVG(f.latency_ms),2) AS avg_latency,

ROUND(AVG(f.retry_count),2) AS avg_retries,

ROUND(

(
AVG(f.user_rating)

/

NULLIF(AVG(f.latency_ms),0)

)

*1000

,2)

AS operational_health_score

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

ORDER BY operational_health_score DESC;