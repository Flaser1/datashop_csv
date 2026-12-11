from pipeline import run_pipeline
from config import load_config
from reporting import print_summary


def main():
    config = load_config()
    result = run_pipeline(config.input_path, config.output_dir, batch_size=3)
    print_summary(result)


if __name__ == "__main__":
    main()