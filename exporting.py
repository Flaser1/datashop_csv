import csv
from collections.abc import Iterator
from itertools import batched
from pathlib import Path
from tempfile import TemporaryDirectory


CLEAN_COLUMNS = ["order_id", "customer_name", "status", "amount", "country", "note"]
REJECTED_COLUMNS = ["source_file", "record_number", "raw_order_id", "error_type", "reason"]


def export_stream(
    output_dir: Path, rows: Iterator[tuple[bool, dict]], batch_size: int
) -> dict[str, int]:
    if type(batch_size) is not int:
        raise ValueError("Batch size must be int")
    if batch_size < 1:
        raise ValueError("Batch size must be positive")

    output_dir.mkdir(parents=True, exist_ok=True)
    clean_count = 0
    rejected_count = 0
    batch_count = 0

    with TemporaryDirectory(dir=output_dir) as temp_dir:
        clean_path = Path(temp_dir) / "clean_orders.csv"
        rejected_path = Path(temp_dir) / "rejected_orders.csv"

        with (
            clean_path.open("w", encoding="utf-8", newline="") as clean_file,
            rejected_path.open("w", encoding="utf-8", newline="") as rejected_file,
        ):
            clean_writer = csv.DictWriter(clean_file, fieldnames=CLEAN_COLUMNS, delimiter=";")
            rejected_writer = csv.DictWriter(rejected_file, fieldnames=REJECTED_COLUMNS, delimiter=";")
            clean_writer.writeheader()
            rejected_writer.writeheader()

            for batch in batched(rows, batch_size):
                clean_writer.writerows(row for accepted, row in batch if accepted)
                rejected_writer.writerows(row for accepted, row in batch if not accepted)

                accepted_count = sum(accepted for accepted, _ in batch)
                clean_count += accepted_count
                rejected_count += len(batch) - accepted_count
                batch_count += 1

        clean_path.replace(output_dir / clean_path.name)
        rejected_path.replace(output_dir / rejected_path.name)

    return {
        "input_rows_count": clean_count + rejected_count,
        "clean_count": clean_count,
        "rejected_count": rejected_count,
        "batch_count": batch_count,
    }