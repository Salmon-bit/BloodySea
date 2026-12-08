import csv
from pathlib import Path

import arcade

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_FILE = BASE_DIR / "assets" / "lore" / "story.csv"
DEFAULT_FONT = BASE_DIR / "assets" / "fonts" / "story_font.ttf"


class Prologue(arcade.Scene):
    def __init__(
        self,
        lang: str = "ru",
        file: str | Path = DEFAULT_FILE,
        font: str | Path = DEFAULT_FONT,
        font_name: str = "Story Font",
    ):
        super().__init__()

        with open(file, "r", encoding="utf-8") as csvfile:
            csv_reader = csv.reader(csvfile, delimiter=",")
            self.data = list(csv_reader)[1:]

        self.lang = 1 if lang == "ru" else 2
        self.index = 0
        arcade.load_font(str(font))
        self.font = font_name

    def get_cur_row(self) -> tuple[str, arcade.types.Color, bool, str, int]:
        row = self.data[self.index]
        is_flag = row[4].strip().lower() in ("true", "1", "yes")
        return (
            row[self.lang],
            self.get_color(row[3]),
            is_flag,
            row[5],
            int(row[6]),
        )

    @staticmethod
    def get_color(color: str) -> arcade.types.Color:
        return getattr(arcade.color, color.strip().upper(), arcade.color.BLACK)

    def next_row(self):
        self.index += 1
        if self.index >= len(self.data):
            self.index = len(self.data) - 1


if __name__ == "__main__":
    pl = Prologue("en")
    print(pl.get_cur_row())
    pl.next_row()
    print(pl.get_cur_row())
