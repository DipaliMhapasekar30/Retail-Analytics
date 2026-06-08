# End-to-End Retail Sales Analytics Pipeline

A comprehensive data engineering and business intelligence project that builds a complete data architecture pipeline—moving from raw data ingestion and automated Python cleaning to relational data warehousing in PostgreSQL, and concluding with an interactive executive dashboard in Power BI.

## 🛠️ Tech Stack & Architecture
* **Data Ingestion & Cleaning:** Python 3.11, Pandas
* **Database Engine:** PostgreSQL 18, pgAdmin 4
* **Business Intelligence & Data Modeling:** Power BI Desktop, DAX (Data Analysis Expressions)

## 📁 Project Structure
```text
Retail_Analytics_Project/
├── data/
│   ├── retail_sales_dataset.csv     # Raw Kaggle Dataset
│   └── clean_retail_sales.csv      # Processed Output from Python
├── script/
│   ├── data_cleaning.py            # Automated ETL/Data Cleaning Script
│   └── retail_analysis_queries.sql # Database Schemas & KPI Queries
└── dashboards/
    └── Retail_Executive_Dashboard.pbix # Interactive Power BI Dashboard
    └── Dashboard_perview.png