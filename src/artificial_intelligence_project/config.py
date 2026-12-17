from typing import TypedDict
import json
from pathlib import Path

class ConfigFileSchema(TypedDict):
    windowWidth: int
    windowHeight: int
    frameRate: int
    fullScreen: bool
    masterVolume: float

DEFAULT_CONFIG: ConfigFileSchema = {
    "windowWidth": 1920,
    "windowHeight": 1080,
    "frameRate": 60,
    "fullScreen": False,
    "masterVolume": 1.0,
}

class ConfigFileHandler():
    def __init__(self, filePath: str | Path):
        self.filepath: Path = Path(filePath)

    def load(self) -> ConfigFileSchema:
        if not self.filepath.exists():
            self.save(DEFAULT_CONFIG)
            return DEFAULT_CONFIG.copy()

        with open(self.filepath, "r", encoding="utf-8") as configFile:
            return json.load(configFile)

    def save(self, data: ConfigFileSchema) -> None:
        with open(self.filepath, "w", encoding="utf-8") as configFile:
            json.dump(data, configFile, indent=4)