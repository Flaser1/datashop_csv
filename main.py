

from pipeline import run_pipeline
from config import load_config
from transformations import normalize_orders


def main():
    config = load_config()
    orders = run_pipeline(config.input_path, config.output_dir)
    clean_orders, rejected_orders, accepted_ids = normalize_orders(orders)

    print(clean_orders)
    print(rejected_orders)
    print(accepted_ids)





if __name__ == "__main__":
    main()