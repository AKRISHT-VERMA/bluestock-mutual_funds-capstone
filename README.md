# Bluestock Mutual Fund Analytics

### End-to-End Data Analytics, Financial Analysis & Business Intelligence

An end-to-end mutual fund analytics project built using Python, SQL, SQLite, and Power BI to analyze mutual fund performance, investor behavior, investment trends, and portfolio risk.

---

## 1. Project Overview

The **Bluestock Mutual Fund Analytics** project focuses on transforming raw mutual fund datasets into meaningful financial and business insights.

The project follows a structured data analytics workflow, beginning with data ingestion and cleaning, followed by database development, exploratory data analysis, financial performance evaluation, advanced analytics, and interactive dashboard development.

The analysis explores two major areas:

- **Investor Analytics:** Understanding investor demographics, transactions, SIP investments, folio growth, and investment behavior.
- **Mutual Fund Analytics:** Evaluating fund returns, risk-adjusted performance, benchmark relationships, sector allocation, and portfolio characteristics.

The ultimate objective is to create a comprehensive analytical solution that makes mutual fund data easier to understand and evaluate.

## 2. Project Objectives

- Develop a structured data ingestion and ETL workflow.
- Clean and prepare mutual fund datasets for analysis.
- Design and implement a relational SQLite database.
- Perform exploratory data analysis on investor and mutual fund datasets.
- Evaluate mutual fund performance using financial metrics.
- Analyze investor demographics, transactions, and SIP investment patterns.
- Study fund risk, returns, and benchmark relationships.
- Perform advanced analytics, including correlation and cohort analysis.
- Develop a risk-based mutual fund recommendation experiment.
- Build an interactive Power BI dashboard.
- Present the findings through a comprehensive project report and presentation.

## 3. Technology Stack

| Category                | Technologies              |
| ----------------------- | ------------------------- |
| Programming Language    | Python                    |
| Data Manipulation       | Pandas, NumPy             |
| Data Visualization      | Matplotlib, Seaborn       |
| Statistical Analysis    | SciPy                     |
| Database                | SQLite                    |
| Query Language          | SQL                       |
| Development Environment | Jupyter Notebook, VS Code |
| Business Intelligence   | Microsoft Power BI        |
| Version Control         | Git, GitHub               |

## 4. Project Structure

```text
bluestock_mf_capstone/
│
├── dashboard/
│   └── bluestock_mf.pbix
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── db/
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
│
├── reports/
│   ├── charts/
│   ├── csv/
│   ├── Final_Report.pdf
│   └── Presentation.pptx
│
├── scripts/
│   ├── data_ingestion.py
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   └── recommender.py
│
├── sql/
│   ├── queries.sql
│   └── schema.sql
│
├── create_database.py
├── load_data.py
├── run_queries.py
├── data_dictionary.md
├── requirements.txt
├── README.md
├── .gitignore
└── bluestock_mf.db
```

### Directory Description

| Directory / File            | Purpose                                            |
| --------------------------- | -------------------------------------------------- |
| `data/raw/`                 | Original source datasets                           |
| `data/processed/`           | Cleaned and prepared datasets                      |
| `data/db/`                  | Additional local database storage                  |
| `notebooks/`                | Jupyter notebooks containing the analysis workflow |
| `scripts/`                  | Supporting Python scripts and utilities            |
| `sql/`                      | Database schema and analytical SQL queries         |
| `dashboard/`                | Power BI dashboard                                 |
| `reports/charts/`           | Exported analytical visualizations                 |
| `reports/csv/`              | Exported analytical CSV files                      |
| `reports/Final_Report.pdf`  | Final project documentation                        |
| `reports/Presentation.pptx` | Project presentation                               |
| `data_dictionary.md`        | Dataset and column documentation                   |
| `requirements.txt`          | Python dependencies                                |
| `create_database.py`        | Creates the SQLite database                        |
| `load_data.py`              | Loads processed datasets into the database         |
| `run_queries.py`            | Executes analytical SQL queries                    |

**Note:** Database files and raw/processed datasets are excluded from Git tracking. They must be available locally to reproduce the complete analysis.

## 5. Project Workflow

The project is divided into five major analytical and development stages.

### Stage 1: Data Ingestion and Preparation

**Notebook:** `01_data_ingestion.ipynb`

- Import the supplied mutual fund datasets.
- Examine dataset structures and column information.
- Understand the available data and its relevance.
- Prepare the datasets for further processing.

**Notebook:** `02_data_cleaning.ipynb`

- Handle missing and inconsistent values.
- Standardize column names and data formats.
- Clean numerical and categorical columns.
- Prepare datasets for database loading and analysis.

### Stage 2: Database Development

**Files:** `sql/schema.sql`, `create_database.py`, `load_data.py`

- Design relational database tables.
- Define table structures and relationships.
- Create the SQLite database.
- Load processed datasets into the database.
- Maintain structured data for SQL-based analysis.

The database is designed to support analytical queries across investor, transaction, fund, and market-related information.

### Stage 3: Exploratory Data Analysis

**Notebook:** `03_eda_analysis.ipynb`

The exploratory analysis focuses on identifying patterns and trends across investor and mutual fund datasets.

**Investor Analysis**

- Investor age distribution.
- Gender distribution.
- Investor transaction patterns.
- SIP investment trends.
- T30 versus B30 investment distribution.
- Folio growth over time.

**Mutual Fund Analysis**

- Fund category distribution.
- Sector-wise allocation.
- Investment and portfolio characteristics.
- Distribution and relationships across selected variables.

### Stage 4: Mutual Fund Performance Analytics

**Notebook:** `04_performance_analytics.ipynb`

Mutual fund schemes are evaluated using financial performance and risk metrics.

| Metric                 | Purpose                                                   |
| ---------------------- | --------------------------------------------------------- |
| CAGR                   | Measures annualized investment growth                     |
| Sharpe Ratio           | Evaluates risk-adjusted returns                           |
| Sortino Ratio          | Evaluates returns relative to downside risk               |
| Alpha                  | Estimates excess return using benchmark regression        |
| Beta                   | Measures sensitivity to benchmark movements               |
| R-squared              | Measures benchmark model explanatory power                |
| Maximum Drawdown       | Measures the largest peak-to-trough decline               |
| Value at Risk (VaR)    | Estimates a loss threshold at a selected confidence level |
| Conditional VaR (CVaR) | Estimates average losses beyond the VaR threshold         |

**Additional analysis includes:**

- Fund performance comparisons.
- Risk and return evaluation.
- Benchmark-based regression analysis.
- Historical drawdown analysis.
- Risk-adjusted fund ranking.

The analysis uses a 252-trading-day annualization convention and a 6.5% risk-free rate for applicable calculations.

### Stage 5: Advanced Analytics

**Notebook:** `05_advanced_analytics.ipynb`

Advanced techniques are used to explore deeper relationships and investment behavior.

The analysis includes:

- **Correlation Analysis:** Examines relationships between mutual fund returns.
- **Rolling Sharpe Ratio:** Evaluates changes in risk-adjusted performance over time.
- **Investor Cohort Analysis:** Studies investor groups based on their first observed transaction year.
- **SIP Continuity Analysis:** Identifies patterns in recurring SIP investments and potentially at-risk investors.
- **Sector Concentration Analysis:** Uses the Herfindahl-Hirschman Index (HHI) to evaluate portfolio concentration.
- **Fund Recommendation Experiment:** Ranks matching mutual funds based on risk appetite and Sharpe ratio.

## 6. Key Analytical Findings

The following are selected observations obtained from the supplied project datasets.

### Investor Insights

| Analysis                   | Observation         |
| -------------------------- | ------------------- |
| Unique Investors           | 5,000               |
| Largest Age Group          | 26–35 years         |
| Share of Largest Age Group | Approximately 40.7% |
| Male Investors             | Approximately 66.7% |
| Female Investors           | Approximately 33.3% |
| T30 SIP Investment         | ₹14.49 Cr           |
| B30 SIP Investment         | ₹7.23 Cr            |

### Investment and Market Insights

| Analysis                    | Observation          |
| --------------------------- | -------------------- |
| Folio Count – January 2022  | 13.26 Cr             |
| Folio Count – December 2025 | 26.12 Cr             |
| Folio Growth                | Approximately 96.98% |
| Banking Sector Allocation   | Approximately 19.2%  |
| IT Sector Allocation        | Approximately 13.4%  |
| Pharma Sector Allocation    | Approximately 12.0%  |

### Performance and Risk Insights

- The performance analysis evaluates 40 mutual fund schemes.
- Daily fund returns are compared with the selected NIFTY100 benchmark.
- Mirae Asset Large Cap Fund – Regular – Growth achieved the highest exported Sharpe and Sortino ratios in the analyzed results.
- SBI Small Cap Direct Plan Growth recorded a maximum drawdown of approximately -52.57% over the analyzed period.
- Rolling 90-day Sharpe ratio analysis was performed for selected funds.
- Historical VaR and CVaR were calculated to examine downside risk.

These findings describe the supplied datasets and historical analysis period. They should not be interpreted as current market-wide statistics or predictions of future performance.

## 7. Database and SQL Analysis

The project uses SQLite to store structured mutual fund data.

**Database Schema:**

```text
sql/schema.sql
```

**Analytical Queries:**

```text
sql/queries.sql
```

**Database Scripts:**

```text
create_database.py
load_data.py
run_queries.py
```

The database supports structured queries and analysis across the available datasets.

The SQL analysis is used to extract meaningful information, compare records, aggregate investment data, and support further analytical work.

## 8. Power BI Dashboard

The project includes an interactive Power BI dashboard developed to present important mutual fund and investor insights.

**Dashboard File:**

```text
dashboard/bluestock_mf.pbix
```

The dashboard provides a visual interface for exploring the project's analytical findings.

Open the `.pbix` file using Microsoft Power BI Desktop. If prompted, configure the required local data source.

## 9. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Jupyter Notebook.
- Microsoft Power BI Desktop for dashboard access.

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd bluestock_mf_capstone
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Prepare the Datasets

Place the original datasets inside:

```text
data/raw/
```

Place the cleaned datasets inside:

```text
data/processed/
```

Follow the project notebooks for the documented ingestion and cleaning workflow.

### Step 5: Create the Database

Run the following command from the project root:

```bash
python create_database.py
```

### Step 6: Load the Processed Data

```bash
python load_data.py
```

The loading script includes duplicate-loading protection. If the database already contains populated fact tables, use a fresh database or an appropriate reset procedure before rerunning the complete loading process.

### Step 7: Execute SQL Queries

```bash
python run_queries.py
```

### Step 8: Run the Jupyter Notebooks

```bash
jupyter notebook
```

Open the `notebooks/` directory and follow the numbered notebooks in sequence.

### Step 9: Open the Power BI Dashboard

Open:

```text
dashboard/bluestock_mf.pbix
```

Configure the required data source if Power BI requests a connection.

## 10. Project Deliverables

| Deliverable                    | Location                                   |
| ------------------------------ | ------------------------------------------ |
| Data Ingestion Notebook        | `notebooks/01_data_ingestion.ipynb`        |
| Data Cleaning Notebook         | `notebooks/02_data_cleaning.ipynb`         |
| EDA Notebook                   | `notebooks/03_eda_analysis.ipynb`          |
| Performance Analytics Notebook | `notebooks/04_performance_analytics.ipynb` |
| Advanced Analytics Notebook    | `notebooks/05_advanced_analytics.ipynb`    |
| Database Schema                | `sql/schema.sql`                           |
| SQL Queries                    | `sql/queries.sql`                          |
| Power BI Dashboard             | `dashboard/bluestock_mf.pbix`              |
| Final Project Report           | `reports/Final_Report.pdf`                 |
| Project Presentation           | `reports/Presentation.pptx`                |
| Analytical Charts              | `reports/charts/`                          |
| Exported CSV Files             | `reports/csv/`                             |
| Data Dictionary                | `data_dictionary.md`                       |

## 11. Limitations

- The analysis is restricted to the datasets supplied for this project.
- Historical performance does not guarantee future returns.
- Certain long-term metrics cannot be calculated when the required historical observations are unavailable.
- Benchmark regression results depend on the selected benchmark and overlapping observations.
- Investor cohorts represent the first observed transaction year in the supplied data, not necessarily the investor's actual first-ever investment year.
- The fund recommendation experiment is an analytical demonstration and should not be treated as personalized investment advice.

## 12. Future Scope

Potential improvements include:

- Automating data ingestion from reliable external financial data sources.
- Introducing scheduled ETL execution.
- Expanding benchmark and portfolio comparisons.
- Developing predictive models for investor behavior and fund performance.
- Improving recommendation methods using additional risk and portfolio characteristics.
- Deploying the analytical solution through a web-based application.

## 13. Author and Project Information

**Project Name:** Bluestock Mutual Fund Analytics

**Project Type:** Data Analytics Capstone Project

**Focus Areas:**

- Data Analytics
- Financial Analytics
- Exploratory Data Analysis
- SQL and Database Management
- Statistical Analysis
- Business Intelligence

**Technologies:** Python, Pandas, NumPy, SciPy, SQLite, SQL, Jupyter Notebook, and Power BI.

---

_This project demonstrates an end-to-end approach to transforming financial datasets into structured analysis, actionable insights, and interactive business intelligence outputs._
