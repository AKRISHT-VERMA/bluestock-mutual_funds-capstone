# Data Dictionary – Bluestock Mutual Fund Analytics

## 1. dim_date

Stores date-related information used across the database.

| Column     | Description                             |
| ---------- | --------------------------------------- |
| date_id    | Unique identifier for each date         |
| date       | Calendar date                           |
| year       | Year extracted from the date            |
| month      | Month number                            |
| quarter    | Quarter of the year                     |
| is_weekday | Indicates whether the date is a weekday |

## 2. dim_fund

Stores details about mutual fund schemes.

| Column             | Description                        |
| ------------------ | ---------------------------------- |
| amfi_code          | Unique AMFI scheme code            |
| fund_house         | Name of the fund house             |
| scheme_name        | Name of the mutual fund scheme     |
| category           | Main fund category                 |
| sub_category       | Fund sub-category                  |
| plan               | Mutual fund plan                   |
| launch_date        | Scheme launch date                 |
| benchmark          | Benchmark index of the scheme      |
| expense_ratio_pct  | Expense ratio in percentage        |
| exit_load_pct      | Exit load in percentage            |
| min_sip_amount     | Minimum SIP investment amount      |
| min_lumpsum_amount | Minimum lump-sum investment amount |
| fund_manager       | Name of the fund manager           |
| risk_category      | Risk classification                |
| sebi_category_code | SEBI category code                 |

## 3. fact_nav

Stores historical Net Asset Value (NAV) data.

| Column    | Description                   |
| --------- | ----------------------------- |
| amfi_code | AMFI scheme code              |
| date      | Date of NAV                   |
| nav       | Net Asset Value of the scheme |

## 4. fact_transactions

Stores mutual fund investor transaction records.

| Column             | Description                   |
| ------------------ | ----------------------------- |
| tx_id              | Unique transaction identifier |
| investor_id        | Investor identifier           |
| transaction_date   | Date of transaction           |
| amfi_code          | AMFI scheme code              |
| transaction_type   | Type of transaction           |
| amount_inr         | Transaction amount in INR     |
| state              | Investor's state              |
| city               | Investor's city               |
| city_tier          | Classification of city        |
| age_group          | Investor age group            |
| gender             | Investor gender               |
| annual_income_lakh | Annual income in lakh         |
| payment_mode       | Mode of payment               |
| kyc_status         | Investor KYC status           |

## 5. fact_performance

Stores mutual fund performance and risk metrics.

| Column             | Description                              |
| ------------------ | ---------------------------------------- |
| amfi_code          | AMFI scheme code                         |
| scheme_name        | Mutual fund scheme name                  |
| fund_house         | Fund house name                          |
| category           | Fund category                            |
| plan               | Scheme plan                              |
| return_1yr_pct     | One-year return percentage               |
| return_3yr_pct     | Three-year return percentage             |
| return_5yr_pct     | Five-year return percentage              |
| benchmark_3yr_pct  | Three-year benchmark return percentage   |
| alpha              | Alpha value                              |
| beta               | Beta value                               |
| sharpe_ratio       | Sharpe ratio                             |
| sortino_ratio      | Sortino ratio                            |
| std_dev_ann_pct    | Annualised standard deviation percentage |
| max_drawdown_pct   | Maximum drawdown percentage              |
| aum_crore          | Assets Under Management in crore         |
| expense_ratio_pct  | Expense ratio percentage                 |
| morningstar_rating | Morningstar rating                       |
| risk_grade         | Risk grade                               |

## 6. fact_portfolio

Stores the stock holdings of mutual fund schemes.

| Column            | Description                 |
| ----------------- | --------------------------- |
| amfi_code         | AMFI scheme code            |
| stock_symbol      | Stock exchange symbol       |
| stock_name        | Name of the stock           |
| sector            | Sector of the stock         |
| weight_pct        | Portfolio weight percentage |
| market_value_cr   | Market value in crore       |
| current_price_inr | Current stock price in INR  |
| portfolio_date    | Date of portfolio data      |

## 7. fact_aum

Stores Assets Under Management data by fund house.

| Column         | Description            |
| -------------- | ---------------------- |
| date           | Reporting date         |
| fund_house     | Name of the fund house |
| aum_lakh_crore | AUM in lakh crore      |
| aum_crore      | AUM in crore           |
| num_schemes    | Number of schemes      |

## 8. fact_sip_industry

Stores industry-level Systematic Investment Plan (SIP) statistics.

| Column                    | Description                      |
| ------------------------- | -------------------------------- |
| month                     | Reporting month                  |
| sip_inflow_crore          | SIP inflow in crore              |
| active_sip_accounts_crore | Active SIP accounts in crore     |
| new_sip_accounts_lakh     | New SIP accounts in lakh         |
| sip_aum_lakh_crore        | SIP AUM in lakh crore            |
| yoy_growth_pct            | Year-over-year growth percentage |

## 9. fact_category_inflows

Stores monthly net inflows across mutual fund categories.

| Column           | Description          |
| ---------------- | -------------------- |
| month            | Reporting month      |
| category         | Mutual fund category |
| net_inflow_crore | Net inflow in crore  |

## 10. fact_industry_folio_count

Stores monthly mutual fund industry folio statistics.

| Column              | Description            |
| ------------------- | ---------------------- |
| month               | Reporting month        |
| total_folios_crore  | Total folios in crore  |
| equity_folios_crore | Equity folios in crore |
| debt_folios_crore   | Debt folios in crore   |
| hybrid_folios_crore | Hybrid folios in crore |
| others_folios_crore | Other folios in crore  |

## 11. fact_benchmark_indices

Stores historical benchmark index values.

| Column      | Description                 |
| ----------- | --------------------------- |
| date        | Date of index observation   |
| index_name  | Name of the benchmark index |
| close_value | Closing index value         |

## Database Summary

| Metric               |           Value |
| -------------------- | --------------: |
| Total tables         |              11 |
| Total records loaded |         128,833 |
| Database             |          SQLite |
| Database file        | bluestock_mf.db |
