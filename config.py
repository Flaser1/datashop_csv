

from dataclasses import dataclass
from pathlib import Path
from dotenv import dotenv_values


@dataclass(frozen=True)
class PipelineConfig:
    input_path: Path
    output_dir: Path


def load_config() -> PipelineConfig:
    base_dir = Path(__file__).resolve().parent
    env_path = base_dir / ".env"
    with env_path.open("r", encoding="utf-8") as file:
        properties = dotenv_values(stream=file, interpolate=False)
        input_path = get_required_value(properties, "INPUT_PATH")
        output_dir = get_required_value(properties, "OUTPUT_DIR")
    return PipelineConfig(
        base_dir / input_path,
        base_dir / output_dir
    )

def get_required_value(properties: dict, key: str):
    value = properties.get(key)
    if value is None or not value.strip():
        raise ValueError(f"in .env {key} is missing")
    return value.strip()
