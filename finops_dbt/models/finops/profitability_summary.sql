
{{ config(materialized='table') }}

WITH provider_summary AS (

    SELECT
        Provider,
        COUNT(DISTINCT Account_ID) AS Total_Accounts,
        COUNT(*) AS Total_Records,
        SUM(DAU) AS Total_Active_User_Days,
        SUM(API_Calls) AS Total_API_Calls,
        SUM(Revenue_USD) AS Total_Revenue_USD,
        SUM(Total_Cost_USD) AS Total_Cost_USD,
        SUM(Profit_USD) AS Total_Profit_USD

    FROM {{ ref('stg_profitability') }}
    GROUP BY Provider
),

overall_summary AS (

    SELECT
        'ALL' AS Provider,
        COUNT(DISTINCT Account_ID) AS Total_Accounts,
        COUNT(*) AS Total_Records,
        SUM(DAU) AS Total_Active_User_Days,
        SUM(API_Calls) AS Total_API_Calls,
        SUM(Revenue_USD) AS Total_Revenue_USD,
        SUM(Total_Cost_USD) AS Total_Cost_USD,
        SUM(Profit_USD) AS Total_Profit_USD

    FROM {{ ref('stg_profitability') }}
)

SELECT
    *,
    ROUND(
        Total_Profit_USD / NULLIF(Total_Revenue_USD, 0) * 100,
        2
    ) AS Profit_Margin_Percent,
    ROUND(
        Total_Cost_USD / NULLIF(Total_Active_User_Days, 0),
        4
    ) AS Cost_Per_User_USD
FROM provider_summary

UNION ALL

SELECT
    *,
    ROUND(
        Total_Profit_USD / NULLIF(Total_Revenue_USD, 0) * 100,
        2
    ) AS Profit_Margin_Percent,
    ROUND(
        Total_Cost_USD / NULLIF(Total_Active_User_Days, 0),
        4
    ) AS Cost_Per_User_USD
FROM overall_summary
