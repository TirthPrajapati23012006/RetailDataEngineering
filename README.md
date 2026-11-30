# Retail Data Engineering Pipeline

A Python-based Retail Data Engineering project that extracts product data from an API, transforms and validates it, and loads it into a PostgreSQL database. The pipeline is orchestrated using Prefect Cloud and tested automatically using GitHub Actions.

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using real-world data engineering tools and practices.

### Architecture

API → Extract → JSON → CSV → Transform & Validate → PostgreSQL (Neon)

Prefect Cloud orchestrates the pipeline, Docker supports containerization, and GitHub Actions runs automated tests.

## Technology Stack

- **Python 3.13** – Pipeline development
- **Pandas** – Data transformation
- **PostgreSQL** – Database
- **Neon** – Cloud PostgreSQL hosting
- **SQLAlchemy** – Database connectivity
- **Docker** – Containerization
- **Prefect Cloud** – Workflow orchestration
- **Pytest** – Automated testing
- **GitHub Actions** – Continuous integration

## Features

- Extracts product data from DummyJSON API.
- Saves raw JSON and converts it into CSV.
- Cleans and transforms product records using Pandas.
- Validates data and handles invalid records.
- Loads data into PostgreSQL.
- Uses UPSERT logic to update existing products.
- Logs pipeline execution.
- Orchestrates ETL tasks using Prefect Cloud.
- Runs automated tests using GitHub Actions.

## Project Structure

```text
RetailDataEngineering/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
│
├── logs/
├── sql/
│   └── create_tables.sql
│
├── src/
│   ├── extract.py
│   ├── json_to_csv.py
│   ├── transform.py
│   ├── validate.py
│   ├── database.py
│   ├── load.py
│   └── logger.py
│
├── tests/
│   └── test_validate.py
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── prefect_flow.py
├── pytest.ini
├── requirements.txt
├── run_pipeline.py
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone -b project https://github.com/TirthPrajapati23012006/RetailDataEngineering.git
cd RetailDataEngineering
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your database connection settings. Never commit your actual `.env` file or database credentials.

### 5. Run the pipeline

```bash
python run_pipeline.py
```

## Automated Testing

Run all tests:

```bash
python -m pytest -v
```

GitHub Actions automatically runs the test suite when code is pushed to or a pull request targets the `project` branch.

## Workflow Orchestration

Prefect Cloud manages the ETL workflow and its scheduled execution.

## Database

The pipeline uses PostgreSQL hosted on Neon. Product records are inserted or updated using PostgreSQL UPSERT functionality.

## Future Improvements

- Add more data quality tests.
- Implement incremental data loading.
- Add SQL-based analytical queries.
- Improve monitoring and failure notifications.

## Author

Computer Engineering Student | Aspiring Data Engineer

GitHub: [TirthPrajapati23012006](https://github.com/TirthPrajapati23012006)