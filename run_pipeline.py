
import logging
import subprocess
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

PIPELINE_STEPS = [
    ("Extract API Data", "src/extract.py"),
    ("Convert JSON to CSV", "src/json_to_csv.py"),
    ("Clean and Transform Data", "src/transform.py"),
    ("Load Data into PostgreSQL", "src/load.py")
]


def run_pipeline():

    logging.info("Retail ETL Pipeline Started")

    for step_name, script_path in PIPELINE_STEPS:

        logging.info("Starting: %s", step_name)

        try:
            subprocess.run(
                [sys.executable, script_path],
                check=True
            )

            logging.info("Completed: %s", step_name)

        except subprocess.CalledProcessError:
            logging.exception("Pipeline failed at: %s", step_name)
            sys.exit(1)

    logging.info("Retail ETL Pipeline Completed Successfully!")


if __name__ == "__main__":
    run_pipeline()
