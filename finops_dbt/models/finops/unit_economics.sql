
{{ config(materialized='table') }}

SELECT
    CAST(Date AS DATE) AS Date,
    Provider,
    Account_ID,

    Total_Cost_USD,
    DAU,
    API_Calls,

    ROUND(
        Total_Cost_USD / NULLIF(DAU, 0),
        4
    ) AS Cost_Per_User_USD,

    ROUND(
        Total_Cost_USD / NULLIF(API_Calls, 0),
        6
    ) AS Cost_Per_API_Call_USD

FROM integrated_usage_cost

WHERE Total_Cost_USD IS NOT NULL
