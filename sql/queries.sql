
-- 1. Top 5 funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT
    strftime('%Y-%m', d.full_date) AS month,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_id = d.date_id
GROUP BY month
ORDER BY month;


-- 3. Monthly SIP inflow and YoY growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM source_monthly_sip
ORDER BY month;


-- 4. Transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Funds with expense ratio below 1%
SELECT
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
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 7. Fund distribution by risk category
SELECT
    risk_category,
    COUNT(*) AS number_of_funds
FROM dim_fund
GROUP BY risk_category
ORDER BY number_of_funds DESC;



-- 8. Top 10 funds outperforming their benchmark
SELECT
    f.scheme_name,
    p.return_3yr_pct,
    p.benchmark_3yr_pct,
    p.alpha
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.return_3yr_pct > p.benchmark_3yr_pct
ORDER BY alpha DESC
LIMIT 10;


-- 9. Top 10 stocks by portfolio market value
SELECT
    stock_name,
    stock_symbol,
    sector,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM source_portfolio_holdings
GROUP BY stock_name, stock_symbol, sector
ORDER BY total_market_value_cr DESC
LIMIT 10;


-- 10. Transaction breakdown by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;
