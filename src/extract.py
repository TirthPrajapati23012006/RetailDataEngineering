
import requests
import json
import os
import logging
from datetime import datetime

# API URL
API_URL = "https://dummyjson.com/products?limit=100"

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def extract_products():

    try:
        logging.info("Starting product extraction")

        # Send API request
        response = requests.get(API_URL, timeout=30)

        # Check HTTP response
        response.raise_for_status()

        # Convert response into Python dictionary
        data = response.json()

        # Get products
        products = data["products"]

        logging.info(f"Extracted {len(products)} products")

        # Generate timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save raw JSON
        json_path = os.path.join(
            RAW_DIR,
            f"products_{timestamp}.json"
        )

        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        logging.info(f"JSON saved: {json_path}")

        return products

    except requests.exceptions.RequestException as error:
        logging.error(f"API request failed: {error}")
        raise

    except (ValueError, KeyError) as error:
        logging.error(f"Invalid API response: {error}")
        raise


if __name__ == "__main__":

    products = extract_products()

    print(f"Total products extracted: {len(products)}")
