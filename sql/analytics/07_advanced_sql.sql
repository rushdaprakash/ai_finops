/*=========================================================
 AI FINOPS ADVANCED SQL ANALYTICS
 Author : Rushda Prakash

 Purpose:
 Demonstrate advanced SQL concepts including:

 • Window Functions
 • CTEs
 • Ranking
 • Running Totals
 • Moving Averages
 • LAG / LEAD
 • NTILE
 • CASE
 • Correlated Subqueries

=========================================================*/


----------------------------------------------------------
-- Query 1
-- Rank Departments by AI Spend
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(f.cost_usd),6) AS total_spend,

RANK() OVER(

ORDER BY SUM(f.cost_usd) DESC

) AS department_rank

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department;



----------------------------------------------------------
-- Query 2
-- Dense Rank Models by Average Rating
----------------------------------------------------------

SELECT

m.model_used,

ROUND(AVG(f.user_rating),2) AS avg_rating,

DENSE_RANK() OVER(

ORDER BY AVG(f.user_rating) DESC

) AS rating_rank

FROM fact_ai_usage f

JOIN dim_model m
ON f.model_id=m.model_id

GROUP BY m.model_used;



----------------------------------------------------------
-- Query 3
-- Row Number for Highest Cost Requests
----------------------------------------------------------

SELECT

request_id,

cost_usd,

ROW_NUMBER() OVER(

ORDER BY cost_usd DESC

) AS row_num

FROM fact_ai_usage;



----------------------------------------------------------
-- Query 4
-- Running Monthly AI Spend
----------------------------------------------------------

WITH monthly_cost AS (

SELECT

DATE_TRUNC('month',timestamp) AS month,

SUM(cost_usd) AS monthly_spend

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

)

SELECT

month,

monthly_spend,

SUM(monthly_spend)

OVER(

ORDER BY month

) AS running_total

FROM monthly_cost;



----------------------------------------------------------
-- Query 5
-- Moving Average of Monthly Spend
----------------------------------------------------------

WITH monthly_cost AS (

SELECT

DATE_TRUNC('month',timestamp) AS month,

SUM(cost_usd) AS spend

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

)

SELECT

month,

ROUND(spend,6),

ROUND(

AVG(spend)

OVER(

ORDER BY month

ROWS BETWEEN 2 PRECEDING AND CURRENT ROW

)

,6)

AS moving_average

FROM monthly_cost;



----------------------------------------------------------
-- Query 6
-- Month-over-Month Spend Growth
----------------------------------------------------------

WITH monthly_cost AS (

SELECT

DATE_TRUNC('month',timestamp) AS month,

SUM(cost_usd) AS spend

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

)

SELECT

month,

ROUND(spend,6),

ROUND(

LAG(spend)

OVER(

ORDER BY month

)

,6)

AS previous_month,

ROUND(

spend -

LAG(spend)

OVER(

ORDER BY month

)

,6)

AS difference

FROM monthly_cost;



----------------------------------------------------------
-- Query 7
-- Lead Function
----------------------------------------------------------

WITH monthly_cost AS (

SELECT

DATE_TRUNC('month',timestamp) AS month,

SUM(cost_usd) AS spend

FROM fact_ai_usage

GROUP BY DATE_TRUNC('month',timestamp)

)

SELECT

month,

ROUND(spend,6),

ROUND(

LEAD(spend)

OVER(

ORDER BY month

)

,6)

AS next_month

FROM monthly_cost;



----------------------------------------------------------
-- Query 8
-- Divide Requests into Cost Quartiles
----------------------------------------------------------

SELECT

request_id,

cost_usd,

NTILE(4)

OVER(

ORDER BY cost_usd DESC

)

AS cost_quartile

FROM fact_ai_usage;



----------------------------------------------------------
-- Query 9
-- CASE Statement
-- Cost Classification
----------------------------------------------------------

SELECT

request_id,

cost_usd,

CASE

WHEN cost_usd >= 0.002 THEN 'High Cost'

WHEN cost_usd >= 0.001 THEN 'Medium Cost'

ELSE 'Low Cost'

END AS cost_category

FROM fact_ai_usage;



----------------------------------------------------------
-- Query 10
-- Departments Spending Above Average
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(f.cost_usd),6) AS spend

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department

HAVING

SUM(f.cost_usd)

>

(

SELECT

AVG(department_total)

FROM

(

SELECT

SUM(cost_usd) AS department_total

FROM fact_ai_usage

GROUP BY department_id

) x

);



----------------------------------------------------------
-- Query 11
-- Top 10 Percent Most Expensive Requests
----------------------------------------------------------

SELECT *

FROM

(

SELECT

request_id,

cost_usd,

NTILE(10)

OVER(

ORDER BY cost_usd DESC

)

AS decile

FROM fact_ai_usage

)t

WHERE decile=1;



----------------------------------------------------------
-- Query 12
-- Window Aggregate
----------------------------------------------------------

SELECT

request_id,

cost_usd,

SUM(cost_usd)

OVER()

AS enterprise_total_cost

FROM fact_ai_usage;



----------------------------------------------------------
-- Query 13
-- Percentage Contribution
----------------------------------------------------------

SELECT

d.department,

ROUND(SUM(cost_usd),6) AS spend,

ROUND(

100*

SUM(cost_usd)

/

SUM(

SUM(cost_usd)

)

OVER()

,2)

AS contribution_percent

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department;





----------------------------------------------------------
-- Query 14
-- Cost Ranking Inside Every Department
----------------------------------------------------------

SELECT

d.department,

f.request_id,

f.cost_usd,

ROW_NUMBER()

OVER(

PARTITION BY f.department_id

ORDER BY f.cost_usd DESC

)

AS department_rank

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id = d.department_id;



----------------------------------------------------------
-- Query 15
-- Executive Score
----------------------------------------------------------

SELECT

d.department,

ROUND(

AVG(user_rating)

/

NULLIF(

AVG(cost_usd),

0

)

,2)

AS efficiency_score,

RANK()

OVER(

ORDER BY

AVG(user_rating)

/ NULLIF(

AVG(cost_usd),

0

)

DESC

)

AS executive_rank

FROM fact_ai_usage f

JOIN dim_department d
ON f.department_id=d.department_id

GROUP BY d.department;