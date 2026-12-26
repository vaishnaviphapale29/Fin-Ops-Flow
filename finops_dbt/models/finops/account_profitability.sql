
{{ config(materialized='table') }}

SELECT
    Provider,
    Account_ID,

    COUNT(*) AS Total_Records,
    SUM(DAU) AS Total_Active_User_Days,
    SUM(API_Calls) AS Total_API_Calls,

    ROUND(SUM(Revenue_USD), 2) AS Total_Revenue_USD,
    ROUND(SUM(Total_Cost_USD), 2) AS Total_Cost_USD,
    ROUND(SUM(Profit_USD), 2) AS Total_Profit_USD,

    ROUND(
        SUM(Profit_USD)
        / NULLIF(SUM(Revenue_USD), 0) * 100,
        2
    ) AS Overall_Profit_Margin_Percent,

    ROUND(
        SUM(Total_Cost_USD) / NULLIF(SUM(DAU), 0),
        4
    ) AS Cost_Per_User_USD,

    ROUND(
        SUM(Revenue_USD) / NULLIF(SUM(DAU), 0),
        4
    ) AS Revenue_Per_User_USD

FROM {{ ref('stg_profitability') }}

GROUP BY Provider, Account_ID
