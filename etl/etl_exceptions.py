import json
from typing import List, Dict
import logging
import csv
import yaml

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
# Extract: JSON → Python obj
def extract_json(file) -> List[Dict]:
    try:
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            logging.debug(f"Extracted {len(data)} records from JSON.")
            logging.debug(data)
            return data
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logging.error(f"Failed to extract JSON: {e}")
        return []


# Transform: Python obj → CSV
def transform_to_csv(data: List[Dict], csv_path: str):
    try:
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            # create object ready to csv transformation
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            # headers in first line
            writer.writeheader()
            for row in data:
            # add by one line to csv file
                writer.writerow(row)

        with open(csv_path, 'r', encoding='utf-8') as f:
            logging.debug(f.read())

    except (FileNotFoundError, csv.Error) as e:
        logging.error(f"Failed to convert to csv: {e}")

# Transform: CSV → python
def transform_to_python(csv_file: str):
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            csv_reader = csv.DictReader(f)
            data = list(csv_reader)

            logging.debug(f"Loaded {len(data)} records from CSV.")
            logging.debug(data)
            return data
    except (FileNotFoundError, csv.Error) as e:
        logging.error(f"Failed to read csv: {e}")
        return []


# Transform: python → YAML
def transform_to_yaml(data: List[Dict], yaml_path: str):
    try:
        with open(yaml_path, 'w', encoding='utf-8') as f:
            logging.debug(f"Loaded {len(data)} records from python.")
            return yaml.dump(data, f)
    except (yaml.YAMLError) as e:

        logging.error(f"Failed to convert to yaml: {e}")

if __name__ == "__main__":
    data = extract_json('people.json')
    csv_file = transform_to_csv(data, 'people.csv')
    python_obj = transform_to_python('people.csv')
    yaml_file = transform_to_yaml(python_obj, 'people.yaml')
