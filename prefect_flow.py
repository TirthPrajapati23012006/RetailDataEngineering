import subprocess
import sys
from pathlib import Path

from prefect import flow, task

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
    for step_name, script_path in PIPELINE_STEPS:
        run_pipeline_step(step_name, script_path)


if __name__ == "__main__":
    retail_etl_flow()