

from pathlib import Path
import csv


def write_csv(path: Path, columns: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns, delimiter=";")
        writer.writeheader()
        writer.writerows(rows)

def export_orders(output_dir: Path, clean: list[dict], rejected: list[dict]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(
        output_dir / "clean_orders.csv",
        ["order_id", "customer_name", "status", "amount", "country", "note"],
        clean
    )
    write_csv(
        output_dir / "rejected_orders.csv",
        ["source_file", "record_number", "raw_order_id", "error_type", "reason"],
        rejected
    )