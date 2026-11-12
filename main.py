

from pipeline import run_pipeline
from config import load_config


def main():
    config = load_config()
    run_pipeline(config.input_path, config.output_dir)






if __name__ == "__main__":
    main()