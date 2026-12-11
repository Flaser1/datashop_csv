from ingestion import iter_orders
from contextlib import closing
from pathlib import Path
from exporting import export_stream
from transformations import iter_transformed


def run_pipeline(input_path: Path, output_path: Path, batch_size: int):
    with closing(iter_orders(input_path)) as rows:
        transformed = iter_transformed(rows, input_path.name)
        counts = export_stream(output_path, transformed, batch_size)
    return {"source_file": input_path.name, **counts}
