import subprocess
import sys
from pathlib import Path
import os
from prefect.blocks.system import Secret
from prefect import flow, task
from prefect.runner.storage import GitRepository

PROJECT_DIR = Path(__file__).parent

PIPELINE_STEPS = [
    ("Extract API Data", "src/extract.py"),
    ("Convert JSON to CSV", "src/json_to_csv.py"),
    ("Clean and Transform Data", "src/transform.py"),
    ("Load Data into PostgreSQL", "src/load.py"),
]


@task(retries=2, retry_delay_seconds=10)
def run_pipeline_step(step_name, script_path):
    print(f"Starting: {step_name}")

    subprocess.run(
        [sys.executable, str(PROJECT_DIR / script_path)],
        cwd=PROJECT_DIR,
        check=True
    )

    print(f"Completed: {step_name}")


@flow(name="Retail ETL Pipeline")
def retail_etl_flow():

    # Retrieve Neon credentials from Prefect Cloud
    database_secret = Secret.load("neon-database-url")
    os.environ["DATABASE_URL"] = database_secret.get()

    # Execute ETL pipeline
    for step_name, script_path in PIPELINE_STEPS:
        run_pipeline_step(step_name, script_path)
        
if __name__ == "__main__":

    source = GitRepository(
        url="https://github.com/TirthPrajapati23012006/RetailDataEngineering.git",
        branch="project"
    )

    deployment_flow = flow.from_source(
        source=source,
        entrypoint="prefect_flow.py:retail_etl_flow"
    )

    deployment_flow.deploy(
        name="retail-etl-deployment",
        work_pool_name="retail-serverless",
        cron="0 9 * * *",
        job_variables={
            "pip_packages": [
                "pandas==3.1.1",
                "requests==2.34.2",
                "SQLAlchemy==2.1.9",
                "psycopg[binary]==3.3.9",
                "python-dotenv==1.2.4"
            ]
        }
    )

    flow.deploy(
    name="retail-etl-deployment",
    work_pool_name="retail-serverless",
    cron="0 9 * * *",
    job_variables={
        "pip_packages": [
            "pandas==3.1.1",
            "requests==2.34.2",
            "SQLAlchemy==2.1.9",
            "psycopg[binary]==3.3.9",
            "python-dotenv==1.2.4"
        ]
    }
)