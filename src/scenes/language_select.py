from pathlib import Path

import arcade
from pyglet.graphics import Batch

from src import constants
from src.resource_loader import load_fonts
from src.sprites.lang_sprite import LangSprite

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ASSETS_FOLDER = BASE_DIR / "assets"
IMAGES_FOLDER = ASSETS_FOLDER / "images"
FONTS_FOLDER = ASSETS_FOLDER / "fonts"


class LanguageSelect(arcade.View):
    def __init__(self) -> None:
        super().__init__()

        self.texts = Batch()

        self.text_ru = arcade.Text(
            "Но перед тес как мы начнем, давайте узнаем на каком языке ВЫ говорите?",
            constants.WINDOW_WIDTH // 2 - 240,
            constants.WINDOW_HEIGHT // 2 + 150,
            batch=self.texts,
            font_name="Press Start 2P",
            font_size=14,
            width=constants.WINDOW_WIDTH - 300,
            multiline=True,
            align="center",
        )
        self.text_en = arcade.Text(
            "But before we start, let us know what language do YOU speak?",
            constants.WINDOW_WIDTH // 2 - 240,
            constants.WINDOW_HEIGHT // 2 + 50,
            batch=self.texts,
            font_name="Press Start 2P",
            font_size=14,
            width=constants.WINDOW_WIDTH - 300,
            multiline=True,
            align="center",
        )

        self.en_sprite = LangSprite(
            str(IMAGES_FOLDER / "en_flag_normal.png"),
            str(IMAGES_FOLDER / "en_flag_hover.png"),
            1.5,
            constants.WINDOW_WIDTH // 2 - 120,
            constants.WINDOW_HEIGHT // 2 - 120,
        )
        self.ru_sprite = LangSprite(
            str(IMAGES_FOLDER / "ru_flag_normal.png"),
            str(IMAGES_FOLDER / "ru_flag_hover.png"),
            1.5,
            constants.WINDOW_WIDTH // 2 + 120,
            constants.WINDOW_HEIGHT // 2 - 120,
        )

        self.flags = arcade.SpriteList()
        self.flags.append(self.en_sprite)
        self.flags.append(self.ru_sprite)

    def on_draw(self):
        self.texts.draw()
        self.flags.draw()

    def on_mouse_motion(self, x, y, dx, dy):
        for sp in self.flags:
            if sp in arcade.get_sprites_at_point((x, y), self.flags):
                sp.hover(True)
            else:
                sp.hover(False)


if __name__ == "__main__":
    load_fonts()

    window = arcade.Window(
        width=constants.WINDOW_WIDTH,
        height=constants.WINDOW_HEIGHT,
        title=constants.WINDOW_TITLE,
    )
    window.show_view(LanguageSelect())

    arcade.run()
