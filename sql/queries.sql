
-- 1. Top 5 funds by AUM

SELECT
    f.amfi_code,
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
WHERE p.aum_crore IS NOT NULL
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month

SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 4) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;


-- 3. SIP inflow YoY growth

SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_industry
ORDER BY month;


-- 4. Transactions by state

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
WHERE state IS NOT NULL
GROUP BY state
ORDER BY total_amount_inr DESC;


-- 5. Funds with expense ratio below 1%

SELECT
    amfi_code,
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;


-- 6. Top 10 funds by 3-year returns

SELECT
    f.scheme_name,
    f.fund_house,
    p.return_3yr_pct,
    p.risk_grade
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 7. Investment analysis by age group

SELECT
    age_group,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS unique_investors,
    ROUND(SUM(amount_inr), 2) AS total_investment
FROM fact_transactions
WHERE age_group IS NOT NULL
GROUP BY age_group
ORDER BY total_investment DESC;


-- 8. Top 10 stocks by average portfolio weight

SELECT
    stock_symbol,
    stock_name,
    sector,
    COUNT(DISTINCT amfi_code) AS number_of_funds,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct
FROM fact_portfolio
WHERE weight_pct IS NOT NULL
GROUP BY stock_symbol, stock_name, sector
ORDER BY average_weight_pct DESC
LIMIT 10;


-- 9. AUM by fund house

SELECT
    fund_house,
    date,
    ROUND(aum_crore, 2) AS aum_crore,
    num_schemes
FROM fact_aum
ORDER BY fund_house, date;


-- 10. Monthly benchmark index returns

WITH monthly_index AS (
    SELECT
        strftime('%Y-%m', date) AS month,
        index_name,
        AVG(close_value) AS average_close
    FROM fact_benchmark_indices
    GROUP BY month, index_name
),
index_returns AS (
    SELECT
        month,
        index_name,
        average_close,
        LAG(average_close) OVER (
            PARTITION BY index_name
            ORDER BY month
        ) AS previous_month_close
    FROM monthly_index
)
SELECT
    month,
    index_name,
    ROUND(average_close, 2) AS average_close,
    ROUND(
        (average_close - previous_month_close)
        * 100.0 / previous_month_close,
        2
    ) AS monthly_return_pct
FROM index_returns
ORDER BY index_name, month;
