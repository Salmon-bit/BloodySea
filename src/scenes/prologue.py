import csv
from pathlib import Path

import arcade
from arcade.text import Text

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_FILE = BASE_DIR / "assets" / "lore" / "story.csv"
DEFAULT_FONT = BASE_DIR / "assets" / "fonts" / "story_font.ttf"
TEXT_DELAY = 0.1


class Prologue(arcade.View):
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

        self.text_data = self.get_cur_row()[0]
        self.cur_text = Text(self.text_data[0], 10, 10, font_name=self.font)
        self.cur_color = arcade.color.WHITE
        self.text_index = 0
        self.image = arcade.SpriteList()
        self.colored_texts = []

        self.text_timer = 0

        self.done = False

    def get_cur_row(self) -> tuple[str, arcade.types.Color, bool, str]:
        row = self.data[self.index]
        is_flag = row[4].strip().lower() in ("true", "1", "yes")
        return (
            row[self.lang],
            self.get_color(row[3]),
            is_flag,
            row[5],
        )

    @staticmethod
    def get_color(color: str) -> arcade.types.Color:
        return getattr(arcade.color, color.strip().upper(), arcade.color.BLACK)

    def next_row(self):
        self.index += 1
        if self.index >= len(self.data):
            self.index = len(self.data) - 1

    def on_draw(self):
        self.clear()

        self.cur_text.draw()
        self.image.draw()

    def on_update(self, delta_time: float):
        self.text_timer += delta_time
        if self.text_timer >= TEXT_DELAY:
            self.text_timer = 0
            if self.text_index + 1 < len(self.text_data):
                self.text_index += 1
                self.cur_text.text = (
                    self.cur_text.text + self.text_data[self.text_index]
                )
            else:
                self.text_index = 0
                self.next_row()
                if not self.done:
                    self.text_data, self.cur_color, new_line, ___ = self.get_cur_row()
                    if not new_line:
                        self.cur_text.text += " "
                    else:
                        self.cur_text.text = self.text_data[0]
                        return
                    self.cur_text.text += self.text_data[0]


if __name__ == "__main__":
    window = arcade.Window()
    pl = Prologue("en")
    window.show_view(pl)

    arcade.run()
