
{{ config(materialized='table') }}

SELECT
    Billing_Date,
    Provider,

    ROUND(SUM(Cost_USD), 2) AS Total_Daily_Cost_USD,

    COUNT(DISTINCT Account_ID) AS Total_Accounts,

    COUNT(DISTINCT Service) AS Total_Services

FROM {{ ref('stg_billing') }}

GROUP BY
    Billing_Date,
    Provider

ORDER BY
    Billing_Date,
    Provider
