from pathlib import Path
import yaml

from pflmake.errors import PflmakeError

CONFIG_FILE_NAME = "config.yaml"


def load_config(class_dir: Path) -> dict[str, str]:
    config_file = class_dir / CONFIG_FILE_NAME
    if not config_file.is_file():
        return {}

    with open(config_file, encoding="utf-8") as file:
        try:
            data = yaml.safe_load(file)
        except yaml.YAMLError as error:
            raise PflmakeError(f"Error: Could not read '{config_file}'.") from error

    return data if isinstance(data, dict) else {}


def write_config(class_dir: Path, answers: dict[str, str]) -> None:
    with open(class_dir / CONFIG_FILE_NAME, "w", encoding="utf-8") as file:
        yaml.safe_dump(answers, file, allow_unicode=True)