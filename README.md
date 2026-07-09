# 🚀 Enterprise Data Quality & Analytics Pipeline

## 📌 Project Overview
An end-to-end Data Engineering and Analytics pipeline designed to process over **300,000+ E-commerce records** (Olist Dataset). This project serves a dual purpose:
1. **Data Quality Monitoring:** Automates the detection and logging of anomalous data (duplicates, nulls, invalid values) via a Rules Engine before it enters the final Data Warehouse.
2. **Business Analytics:** Provides an interactive dashboard for stakeholders to view both E-commerce KPIs (Revenue, Top Products) and Data Governance metrics.

## 🛠️ Tech Stack
- **Database:** MySQL (Staging Tables, Stored Procedures, Error Logging)
- **ETL / Orchestration:** Python 3 (Pandas, SQLAlchemy, MySQL-Connector)
- **Data Visualization:** Power BI
- **Dataset:** Olist E-commerce Dataset (Customers, Orders, Items, Products)

## 🏗️ Architecture & Workflow
1. **High-Speed Data Ingestion (`load_data.py`):** 
   - A Python-based ingestion script utilizing `pandas` and `sqlalchemy` to perform bulk inserts of raw CSV data into MySQL Staging tables within seconds.
2. **Data Quality Rules Engine (`03_plsql_procedures.sql`):** 
   - A MySQL Stored Procedure (`run_dq_checks`) acting as a gatekeeper. It executes business validation rules (e.g., Duplicate Customer IDs, Missing Product Weights, Invalid Prices) and logs bad records into a centralized `error_log` table.
3. **Python Orchestrator (`main.py`):** 
   - Connects to MySQL, triggers the Quality Rules Engine, and extracts the generated error logs into an automated Excel exception report.
4. **Interactive BI Dashboard:** 
   - A Power BI dashboard connected directly to the MySQL database and the Excel reports, providing interactive cross-filtering on Revenue, Top Cities, and Data Quality KPIs.

## 📊 Power BI Dashboard
The interactive Power BI dashboard provides a bird's-eye view of both business performance and data health:
- **Total Revenue (Card):** Displays the total generated revenue (e.g., 13.59M) calculated from clean order items.
- **Top Cities (Bar Chart):** Highlights customer distribution, showing cities like Sao Paulo generating the most orders.
- **Top Product Categories (Donut Chart):** Visualizes the most sold categories (e.g., cama_mesa_banho, beleza_saude).
- **Data Quality Tracker (Column Chart):** Tracks the volume of quarantined records (e.g., 28K+ Duplicate Customer IDs) to alert the engineering team of source system issues.

![Data Quality & Analytics Dashboard](screenshots/dashboard.png)

## 🚀 How to Run Locally
1. Clone the repository and install dependencies: `pip install -r requirements.txt`
2. Configure your MySQL credentials in `python_code/config.py`.
3. Execute SQL scripts in the `database/` folder to spin up the schema and procedures.
4. Run `python python_code/load_data.py` to ingest the raw datasets.
5. Run `python python_code/main.py` to execute the Data Quality pipeline and generate logs.
6. Open the Power BI file, click **Refresh**, and explore the interactive dashboard!
