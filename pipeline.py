

from pathlib import Path
from ingestion import read_orders

def run_pipeline(input_path: Path, output_path: Path):
    return read_orders(input_path)