
{{ config(materialized='view') }}

SELECT
    CAST(Date AS DATE) AS Profitability_Date,
    Provider,
    Account_ID,

    CAST(DAU AS INTEGER) AS DAU,
    CAST(API_Calls AS BIGINT) AS API_Calls,

    CAST(Revenue_USD AS DOUBLE) AS Revenue_USD,
    CAST(Total_Cost_USD AS DOUBLE) AS Total_Cost_USD,
    CAST(Profit_USD AS DOUBLE) AS Profit_USD,

    CAST(Profit_Margin_Percent AS DOUBLE)
        AS Profit_Margin_Percent,

    CAST(Cost_Per_User_USD AS DOUBLE)
        AS Cost_Per_User_USD,

    CAST(Revenue_Per_User_USD AS DOUBLE)
        AS Revenue_Per_User_USD

FROM {{ ref('profitability_data') }}

WHERE Revenue_USD IS NOT NULL
  AND Total_Cost_USD IS NOT NULL
