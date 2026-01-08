import csv
from pathlib import Path

REQUIRED_COLUMNS = {"name", "age", "email"}

def validate_csv_headers(headers: set):
    missing = REQUIRED_COLUMNS - headers
    if missing:
        raise ValueError(f"Missing columns: {missing}")

def process_csv(file_path: str):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("CSV file not found")

    total_rows = 0
    valid_users = 0

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        validate_csv_headers(set(reader.fieldnames))

        for row in reader:
            total_rows += 1
            if row["age"].isdigit() and int(row["age"]) >= 18:
                valid_users += 1

    return {
        "total_rows": total_rows,
        "valid_users": valid_users
    }

if __name__ == "__main__":
    result = process_csv("users.csv")
    print(result)
