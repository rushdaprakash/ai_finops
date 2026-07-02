/*=========================================================
 AI FINOPS RECOMMENDATION ANALYTICS REPORT
 Author : Rushda Prakash

 Purpose:
 Analyze optimization opportunities, recommendation
 trends and enterprise cost-saving strategies.

=========================================================*/


----------------------------------------------------------
-- Business Question 1
-- Which recommendation appears the most?
----------------------------------------------------------

SELECT

recommendations,

COUNT(*) AS occurrences,

ROUND(
100.0 * COUNT(*) /
(SELECT COUNT(*) FROM fact_ai_usage)
,2) AS percentage

FROM fact_ai_usage

GROUP BY recommendations

ORDER BY occurrences DESC;



----------------------------------------------------------
-- Business Question 2
-- Recommendation Distribution by Department
----------------------------------------------------------

SELECT

d.department,

recommendations,

COUNT(*) AS recommendation_count,

ROUND(
SUM(cost_usd),6
) AS associated_cost

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY

d.department,
recommendations

ORDER BY

d.department,
recommendation_count DESC;



----------------------------------------------------------
-- Business Question 3
-- Departments with Highest Optimization Potential
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS optimization_candidates,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),6) AS estimated_savings,

ROUND(
SUM(cost_usd),
6
) AS current_spend

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY estimated_savings DESC;



----------------------------------------------------------
-- Business Question 4
-- Recommendation Distribution by Complexity
----------------------------------------------------------

SELECT

estimated_complexity,

recommendations,

COUNT(*) AS requests

FROM fact_ai_usage

GROUP BY

estimated_complexity,
recommendations

ORDER BY

estimated_complexity,
requests DESC;



----------------------------------------------------------
-- Business Question 5
-- Highest Cost Requests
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
-- Business Question 6
-- Departments with Highest Optimization Opportunity
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS requests,

ROUND(
SUM(cost_usd),
6
) AS current_cost,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS possible_savings

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY possible_savings DESC;



----------------------------------------------------------
-- Business Question 7
-- Savings by AI Model
----------------------------------------------------------

SELECT

m.model_used,

ROUND(
SUM(cost_usd),
6
) AS current_cost,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS savings

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id = m.model_id

GROUP BY m.model_used

ORDER BY savings DESC;



----------------------------------------------------------
-- Business Question 8
-- Optimization Opportunities by Region
----------------------------------------------------------

SELECT

r.region,

COUNT(*) AS requests,

ROUND(
SUM(cost_usd),
6
) AS total_cost,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS estimated_savings

FROM fact_ai_usage f

JOIN dim_region r
ON f.region_id = r.region_id

GROUP BY r.region

ORDER BY estimated_savings DESC;



----------------------------------------------------------
-- Business Question 9
-- Monthly Estimated Savings Trend
----------------------------------------------------------

SELECT

DATE_TRUNC('month',timestamp) AS month,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS monthly_savings

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

ORDER BY month;



----------------------------------------------------------
-- Business Question 10
-- Annual Savings Projection
----------------------------------------------------------

SELECT

ROUND(

SUM(
COALESCE(
estimated_savings_usd,
0
)
)

*365

,2)

AS projected_annual_savings

FROM fact_ai_usage;



----------------------------------------------------------
-- Business Question 11
-- Executive Optimization Matrix
----------------------------------------------------------

SELECT

d.department,

COUNT(*) AS requests,

ROUND(
SUM(cost_usd),
6
) AS total_cost,

ROUND(
AVG(user_rating),
2
) AS average_rating,

ROUND(
AVG(latency_ms),
2
) AS average_latency,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS estimated_savings

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id

GROUP BY d.department

ORDER BY total_cost DESC;



----------------------------------------------------------
-- Business Question 12
-- Overall Recommendation Summary
----------------------------------------------------------

SELECT

COUNT(*) AS total_requests,

COUNT(recommendations) AS recommendations_generated,

ROUND(
SUM(cost_usd),
6
) AS total_cost,

ROUND(
SUM(
COALESCE(
estimated_savings_usd,
0
)
),
6
) AS total_estimated_savings,

ROUND(
100 *
SUM(
COALESCE(
estimated_savings_usd,
0
)
)
/
NULLIF(
SUM(cost_usd),
0
)
,2
) AS optimization_percentage

FROM fact_ai_usage;