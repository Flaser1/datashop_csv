from collections.abc import Generator
import csv
from pathlib import Path

EXPECTED_COLUMNS = ["order_id", "customer_name", "status", "amount", "country", "note"]


def iter_orders(path: Path, max_bytes: int = 50_000_000) -> Generator[tuple[int, dict], None, None]:
    if type(max_bytes) is not int or max_bytes < 1:
        raise ValueError("max_bytes needs to be positive int")
    if path.stat().st_size > max_bytes:
        raise ValueError("Input path exceeds max_bytes size limit")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=";", strict=True)
        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError(f"Unexpected CSV header: {reader.fieldnames}")

        for position, row in enumerate(reader, start=1):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"Wrong nuber of cells: {position}")
            yield position, row