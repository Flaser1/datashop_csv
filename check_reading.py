from pathlib import Path
from contextlib import closing

from ingestion import iter_orders


input_path = Path(__file__).resolve().parent / "data" / "raw" / "orders.csv"
with closing(iter_orders(input_path)) as rows:
    print(next(rows))
    print(next(rows))