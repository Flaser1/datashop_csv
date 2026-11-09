

import csv
from pathlib import Path

EXPECTED_COLUMNS = ["order_id", "customer_name", "status", "amount", "country", "note"]


def read_orders(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError("Columns names do not match")
        rows = list(reader)

    return rows