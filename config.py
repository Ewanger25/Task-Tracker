import json
from pathlib import Path
from typing import Any

# define file paths
CONFIG_DIR = Path.home() / ".config" / "notes"
CONFIG_FILE = CONFIG_DIR / "config.json"
DEFAULT_NOTES_DIR = Path.home() / ".notes"


def load_config(config_path: Path = CONFIG_FILE) -> dict[str, Any]:
    if not config_path.exists():
        return {"notes_dir": str(DEFAULT_NOTES_DIR)}
    with open(config_path, "r") as file:
        return json.load(file)


def save_config(config: dict[str, Any]) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)
