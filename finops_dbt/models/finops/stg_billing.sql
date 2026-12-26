
{{ config(materialized='view') }}

SELECT
    CAST(Date AS DATE) AS Billing_Date,
    Provider,
    Account_ID,
    Service,
    Region,
    Usage_Amount,
    Usage_Unit,
    Cost_USD

FROM all_billing

WHERE Cost_USD IS NOT NULL
  AND Cost_USD >= 0
