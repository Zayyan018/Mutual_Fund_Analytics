# Mutual Fund Analytics – Data Dictionary

## 1. Purpose

This document describes the 10 cleaned datasets used in the Mutual Fund Analytics project. It records column names, data types, definitions, and source datasets.

**Data types:** These are the Pandas data types observed after loading the cleaned CSV files. Date columns are stored as strings in the CSV files and represent dates.

## 2. Dataset documentation

### 2.1 aum_by_fund_house_cleaned.csv

**Rows:** 90  
**Source:** Corresponding raw fund-house AUM dataset.

| Column | Data type | Description |
|---|---|---|
| date | str | Reporting date for the AUM record. |
| fund_house | str | Name of the mutual fund house. |
| aum_lakh_crore | float64 | Assets under management, expressed in lakh crore rupees. |
| aum_crore | int64 | Assets under management, expressed in crore rupees. |
| num_schemes | int64 | Number of schemes managed by the fund house. |

### 2.2 benchmark_indices_cleaned.csv

**Rows:** 8,050  
**Source:** Corresponding raw benchmark index dataset.

| Column | Data type | Description |
|---|---|---|
| date | str | Date of the index record. |
| index_name | str | Name of the benchmark market index. |
| close_value | float64 | Closing value of the index on the recorded date. |

### 2.3 category_inflows_cleaned.csv

**Rows:** 144  
**Source:** Corresponding raw category inflows dataset.

| Column | Data type | Description |
|---|---|---|
| month | str | Reporting month. |
| category | str | Mutual fund category. |
| net_inflow_crore | int64 | Net investment inflow for the category in crore rupees. |

### 2.4 fund_master_cleaned.csv

**Rows:** 40  
**Source:** Fund Master raw dataset.

| Column | Data type | Description |
|---|---|---|
| amfi_code | int64 | Unique AMFI scheme identifier. |
| fund_house | str | Name of the mutual fund house. |
| scheme_name | str | Full name of the mutual fund scheme. |
| category | str | Broad mutual fund category. |
| sub_category | str | More specific classification of the scheme. |
| plan | str | Scheme plan, such as Direct or Regular. |
| launch_date | str | Date on which the scheme was launched. |
| benchmark | str | Benchmark index associated with the scheme. |
| expense_ratio_pct | float64 | Scheme expense ratio expressed as a percentage. |
| exit_load_pct | float64 | Exit load expressed as a percentage. |
| min_sip_amount | int64 | Minimum investment amount for SIP in rupees. |
| min_lumpsum_amount | int64 | Minimum lump-sum investment amount in rupees. |
| fund_manager | str | Name of the fund manager. |
| risk_category | str | Risk classification assigned to the scheme. |
| sebi_category_code | str | SEBI category code associated with the scheme. |

### 2.5 industry_folio_count_cleaned.csv

**Rows:** 21  
**Source:** Corresponding raw industry folio count dataset.

| Column | Data type | Description |
|---|---|---|
| month | str | Reporting month. |
| total_folios_crore | float64 | Total mutual fund folios in crore. |
| equity_folios_crore | float64 | Equity mutual fund folios in crore. |
| debt_folios_crore | float64 | Debt mutual fund folios in crore. |
| hybrid_folios_crore | float64 | Hybrid mutual fund folios in crore. |
| others_folios_crore | float64 | Folios belonging to other categories, in crore. |

### 2.6 investor_transactions_cleaned.csv

**Rows:** 32,778  
**Source:** Corresponding raw investor transactions dataset.

| Column | Data type | Description |
|---|---|---|
| investor_id | str | Identifier assigned to an investor. |
| transaction_date | str | Date on which the transaction occurred. |
| amfi_code | int64 | AMFI scheme identifier associated with the transaction. |
| transaction_type | str | Transaction classification: SIP, Lumpsum, or Redemption. |
| amount_inr | int64 | Transaction amount in Indian rupees. |
| state | str | Indian state associated with the transaction. |
| city | str | City associated with the transaction. |
| city_tier | str | Tier classification of the city. |
| age_group | str | Age-group classification of the investor. |
| gender | str | Gender value recorded in the dataset. |
| annual_income_lakh | float64 | Annual investor income expressed in lakh rupees. |
| payment_mode | str | Payment method used for the transaction. |
| kyc_status | str | Investor KYC status, such as Verified or Pending. |

### 2.7 monthly_sip_inflows_cleaned.csv

**Rows:** 48  
**Source:** Corresponding raw monthly SIP inflows dataset.

| Column | Data type | Description |
|---|---|---|
| month | str | Reporting month. |
| sip_inflow_crore | int64 | Monthly SIP inflow in crore rupees. |
| active_sip_accounts_crore | float64 | Number of active SIP accounts in crore. |
| new_sip_accounts_lakh | float64 | Number of new SIP accounts in lakh. |
| sip_aum_lakh_crore | float64 | SIP-related assets under management in lakh crore rupees. |
| yoy_growth_pct | float64 | Year-on-year growth percentage. Missing values are retained where prior-year comparison data is unavailable. |

### 2.8 nav_history_cleaned.csv

**Rows:** 46,000  
**Source:** NAV history raw dataset.

| Column | Data type | Description |
|---|---|---|
| amfi_code | int64 | AMFI scheme identifier. |
| date | str | Date of the NAV observation. |
| nav | float64 | Net Asset Value of the scheme on that date, in rupees. |

### 2.9 portfolio_holdings_cleaned.csv

**Rows:** 322  
**Source:** Corresponding raw portfolio holdings dataset.

| Column | Data type | Description |
|---|---|---|
| amfi_code | int64 | AMFI scheme identifier. |
| stock_symbol | str | Stock exchange symbol of the holding. |
| stock_name | str | Name of the company or stock. |
| sector | str | Business sector of the holding. |
| weight_pct | float64 | Percentage weight of the holding in the portfolio. |
| market_value_cr | float64 | Market value of the holding in crore rupees. |
| current_price_inr | float64 | Current stock price in Indian rupees. |
| portfolio_date | str | Date of the portfolio holdings record. |

### 2.10 scheme_performance_cleaned.csv

**Rows:** 40  
**Source:** Corresponding raw scheme performance dataset.

| Column | Data type | Description |
|---|---|---|
| amfi_code | int64 | AMFI scheme identifier. |
| scheme_name | str | Full name of the mutual fund scheme. |
| fund_house | str | Name of the mutual fund house. |
| category | str | Mutual fund category. |
| plan | str | Scheme plan, such as Direct or Regular. |
| return_1yr_pct | float64 | Scheme return over one year, expressed as a percentage. |
| return_3yr_pct | float64 | Scheme return over three years, expressed as a percentage. |
| return_5yr_pct | float64 | Scheme return over five years, expressed as a percentage. |
| benchmark_3yr_pct | float64 | Benchmark return over three years, expressed as a percentage. |
| alpha | float64 | Alpha value measuring performance relative to the benchmark. |
| beta | float64 | Beta value measuring sensitivity to market movements. |
| sharpe_ratio | float64 | Risk-adjusted return measured using the Sharpe ratio. |
| sortino_ratio | float64 | Risk-adjusted return measured using the Sortino ratio. |
| std_dev_ann_pct | float64 | Annualised standard deviation, expressed as a percentage. |
| max_drawdown_pct | float64 | Maximum observed peak-to-trough decline, expressed as a percentage. |
| aum_crore | int64 | Scheme assets under management in crore rupees. |
| expense_ratio_pct | float64 | Scheme expense ratio expressed as a percentage. |
| morningstar_rating | int64 | Morningstar rating recorded for the scheme. |
| risk_grade | str | Risk grade assigned to the scheme. |

## 3. Data cleaning notes

- Converted numerical fields to appropriate numeric data types.
- Standardised transaction types to SIP, Lumpsum, and Redemption.
- Removed duplicate records where applicable.
- Validated positive NAV values and positive transaction amounts.
- Checked missing values and invalid dates.
- Retained valid negative category net inflows.
- Retained missing YoY growth values where historical comparison data was unavailable.
- Flagged unusual performance metrics for further review instead of automatically deleting them.
- No missing NAV observations required forward-filling in the supplied NAV dataset.

## 4. Database structure

The cleaned datasets were loaded into SQLite database `bluestock_mf.db`.

The analytical star schema contains:

- `dim_fund` – Fund and scheme information.
- `dim_date` – Calendar information.
- `fact_nav` – Historical NAV records.
- `fact_transactions` – Investor transaction records.
- `fact_performance` – Scheme performance metrics.
- `fact_aum` – Fund-house-level AUM records.

The original cleaned datasets were also loaded into separate `source_*` tables for reference and analysis.

## 5. Project data directory

All cleaned CSV datasets are stored in:

`data/processed/`

The database is stored as:

`bluestock_mf.db`

The SQL schema and analytical queries are stored in:

- `schema.sql`
- `sql/queries.sql`
