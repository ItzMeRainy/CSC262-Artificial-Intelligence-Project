from typing import TypedDict
import json
import pathlib


class ConfigFileSchema(TypedDict):
    windowWidth: int
    windowHeight: int
    fullscreen: bool
    masterVolume: float