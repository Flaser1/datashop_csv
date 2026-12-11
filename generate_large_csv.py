import csv
from pathlib import Path


def main():
    raw_dir = Path(__file__).resolve().parent / "data" / "raw"
    with (raw_dir / "orders.csv").open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        rows = list(reader)
        columns = reader.fieldnames

    with (raw_dir / "orders_large.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, delimiter=";", fieldnames=columns)
        writer.writeheader()
        for group in range(20000):
            for row in rows:
                order_id = int(row["order_id"]) + group * len(rows)
                writer.writerow({**row, "order_id": order_id})


if __name__ == "__main__":
    main()
