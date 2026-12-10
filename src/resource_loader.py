import os
from pathlib import Path

import arcade

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_FOLDER = BASE_DIR / "assets"
FONTS_FOLDER = ASSETS_FOLDER / "fonts"


def load_fonts() -> None:
    for file in os.listdir(FONTS_FOLDER):
        if file.endswith((".ttf", ".otf")):
            arcade.load_font(FONTS_FOLDER / file)
