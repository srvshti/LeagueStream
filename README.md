# Football Leagues ETL with Airflow & Snowflake

An end-to-end data pipeline that ingests, transforms, and loads football league statistics into a Snowflake warehouse, orchestrated by Apache Airflow. Ideal as a reference implementation for building production-grade ETL workflows.

---

## 🔍 Project Overview
This repository demonstrates how to:

- **Extract & transform** raw league data via a Python script (`football_leagues.py`).
- **Stage** processed CSV files in Snowflake using SQL (`upload_stage.sql`).
- **Load** staged data into target tables (`upload_table.sql`).
- **Automate** the sequence and retries through an Airflow DAG (`demo_leagues_dag.py`).
- **Validate** pipeline integrity with unit tests (`test_dag_integrity_default.py`).

## 🚀 Key Features

- **Modular DAG design**: clean separation of Python ETL tasks and Snowflake operations.
- **Two-stage loading**: upload files to an internal Snowflake stage, then COPY into tables.
- **Retry logic & alerts**: built-in Airflow task retries for robust execution.
- **Local & cloud-ready**: includes Dockerfile and Astro CLI config for containerized deployment.
- **Integrated testing**: basic DAG import checks to catch errors before runtime.

## ⚙️ Prerequisites

- **Apache Airflow** (2.x) installed or via Docker/Astro CLI
- **Snowflake** account with warehouse, database, schema access
- **Python** 3.8+ with:
  - `pandas`
  - `snowflake-connector-python`
  - `apache-airflow-providers-snowflake`

## 💾 Installation & Setup

1. **Clone the repo**
   ```bash
   git clone <your-repository-url>
   cd LeagueStream
   ```

2. **Configure Snowflake**
   - Run the DDL in `set_up_snow_queries.sql` to create the stage and `FOOTBALL_LEAGUES` table.
   - In Airflow UI or env vars, set a connection (`snowflake_default`) with your account credentials.

3. **Build / start Airflow**
   - **Locally**:
     ```bash
     pip install -r requirements.txt
     airflow db init
     airflow webserver --port 8080 &
     airflow scheduler &
     ```
   - **Docker/Astro**:
     ```bash
     docker build -t football-etl .
     astro dev start
     ```

4. **Trigger the DAG**
   In the Airflow UI, locate `demo_leagues_dag` and click **Trigger**. Monitor logs for each task.

## 📂 Directory Layout

```
Project/
├── .astro/                Astro CLI settings & DAG tests
│   ├── config.yaml
│   └── test_dag_integrity_default.py
│
├── dags/
│   ├── data/              Generated CSV outputs
│   ├── queries/           SQL scripts for Snowflake stages & loads
│   ├── demo_leagues_dag.py  DAG definition
│   └── football_leagues.py  Python ETL logic
│
├── Dockerfile             Container spec for Airflow & Python
├── requirements.txt       Python dependencies
├── set_up_snow_queries.sql  DDL for Snowflake objects
└── table_snowflake.png    Example table screenshot
```

## 🛠️ Running Tests

```bash
# Ensure Airflow home is set to this directory
pytest .astro/test_dag_integrity_default.py
```

## Ops Edition Improvements

This version adds production-support features that make the pipeline stronger for a System Development Engineer portfolio:

- Removed import-time scraping from `dags/football_leagues.py` so Airflow and CI can import modules safely.
- Added deterministic team IDs using UUID5 to make repeated runs easier to compare and debug.
- Added `dags/validation.py` to fail fast on missing columns, nulls, duplicate team rows, non-numeric standings, and invalid point ranges.
- Inserted a `validate_football_positions` Airflow task before Snowflake staging/loading.
- Added validation tests that can run without Snowflake credentials.

## Resume Bullets

- Hardened an Airflow + Snowflake ETL pipeline by adding pre-load data quality validation, deterministic identifiers, and pipeline integrity tests.
- Refactored Python ETL code to remove import-time side effects, improving Airflow scheduler reliability and making the pipeline safer to test and deploy.
- Implemented fail-fast checks for schema drift, duplicate records, nulls, and invalid numeric values before warehouse loading.
