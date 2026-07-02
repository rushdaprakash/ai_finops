/*=========================================================
 AI FINOPS MODEL INTELLIGENCE REPORT
 Author : Rushda Prakash

 Purpose:
 Compare AI models across cost, performance,
 efficiency and business value.

=========================================================*/


----------------------------------------------------------
-- Business Question 1
-- Which model is used the most?
----------------------------------------------------------

SELECT

m.model_used,

m.provider,

COUNT(*) AS total_requests,

ROUND(
100.0 * COUNT(*) /
(SELECT COUNT(*) FROM fact_ai_usage)
,2) AS usage_percentage

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY
m.model_used,
m.provider

ORDER BY total_requests DESC;



----------------------------------------------------------
-- Business Question 2
-- Which model costs the most?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(SUM(f.cost_usd),6) AS total_cost,

ROUND(AVG(f.cost_usd),8) AS average_cost,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY total_cost DESC;



----------------------------------------------------------
-- Business Question 3
-- Which model has the highest user rating?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.user_rating),2) AS average_rating,

COUNT(*) AS requests

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY average_rating DESC;



----------------------------------------------------------
-- Business Question 4
-- Which model has the lowest latency?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.latency_ms),2) AS average_latency,

MIN(f.latency_ms) AS fastest,

MAX(f.latency_ms) AS slowest

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY average_latency;



----------------------------------------------------------
-- Business Question 5
-- Which model provides the best value?
--
-- Rating per Dollar
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.user_rating),2) AS rating,

ROUND(AVG(f.cost_usd),8) AS avg_cost,

ROUND(

AVG(f.user_rating)

/

NULLIF(AVG(f.cost_usd),0)

,2)

AS rating_per_dollar

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY rating_per_dollar DESC;



----------------------------------------------------------
-- Business Question 6
-- Which model processes the largest prompts?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(prompt_tokens),2) AS avg_prompt_tokens,

ROUND(AVG(completion_tokens),2) AS avg_completion_tokens,

ROUND(
AVG(prompt_tokens + completion_tokens)
,2) AS avg_total_tokens

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY avg_total_tokens DESC;



----------------------------------------------------------
-- Business Question 7
-- Cost Efficiency
--
-- Cost Per 1000 Tokens
----------------------------------------------------------

SELECT

m.model_used,

ROUND(

SUM(f.cost_usd)

/

NULLIF(

SUM(prompt_tokens + completion_tokens)

,0)

*1000

,6)

AS cost_per_1000_tokens

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY cost_per_1000_tokens;



----------------------------------------------------------
-- Business Question 8
-- Model Performance Matrix
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.user_rating),2) AS rating,

ROUND(AVG(f.latency_ms),2) AS latency,

ROUND(AVG(f.cost_usd),8) AS avg_cost,

ROUND(
AVG(prompt_tokens + completion_tokens)
,2) AS avg_tokens

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY rating DESC;



----------------------------------------------------------
-- Business Question 9
-- Which complexity levels use each model?
----------------------------------------------------------

SELECT

m.model_used,

estimated_complexity,

COUNT(*) AS requests,

ROUND(SUM(cost_usd),6) AS spend

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY

m.model_used,

estimated_complexity

ORDER BY

m.model_used,

requests DESC;



----------------------------------------------------------
-- Business Question 10
-- Average Completion Size by Model
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(completion_tokens),2)
AS average_completion_tokens

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY average_completion_tokens DESC;



----------------------------------------------------------
-- Business Question 11
-- AI Model ROI Score
--
-- Higher Rating
-- Lower Cost
-- Lower Latency
----------------------------------------------------------

SELECT

m.model_used,

ROUND(

(

AVG(f.user_rating)

/

NULLIF(
AVG(f.cost_usd),0
)

)

/

NULLIF(
AVG(f.latency_ms),0
)

*10000

,2)

AS roi_score

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY roi_score DESC;



----------------------------------------------------------
-- Business Question 12
-- Executive Recommendation
--
-- Which model should be the enterprise default?
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.user_rating),2) AS rating,

ROUND(AVG(f.cost_usd),8) AS cost,

ROUND(AVG(f.latency_ms),2) AS latency,

ROUND(

(

AVG(f.user_rating)

/

NULLIF(
AVG(f.cost_usd),0
)

)

/

NULLIF(
AVG(f.latency_ms),0
)

*10000

,2)

AS enterprise_score

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY enterprise_score DESC;