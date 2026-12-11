

def print_summary(result: dict) -> None:
    print(f"File: {result['source_file']}")
    print(f"Read: {result['input_rows_count']}")
    print(f"Valid: {result['clean_count']}, Invalid: {result['rejected_count']}")
    print(f"Batches: {result['batch_count']}")