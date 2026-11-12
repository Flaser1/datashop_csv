

from pathlib import Path
from ingestion import read_orders
from exporting import export_orders
from transformations import transform_orders


def run_pipeline(input_path: Path, output_path: Path):
    raw_orders = read_orders(input_path)
    clean, rejected = transform_orders(raw_orders, input_path.name)
    export_orders(output_path, clean, rejected)
