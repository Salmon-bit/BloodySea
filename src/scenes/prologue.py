import csv
from pathlib import Path

import arcade
from arcade.text import Text

from src import constants

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_FILE = BASE_DIR / "assets" / "lore" / "story.csv"
DEFAULT_FONT = BASE_DIR / "assets" / "fonts" / "story_font.ttf"

TEXT_DELAY = 0.01
TEXT_POS = (20, 150)  # Начальная позиция (X, Y) — лучше поднять повыше, т.к. текст растет вниз
FONT_SIZE = 14
LINE_HEIGHT = 24      # Высота одной строки (подберите под размер вашего шрифта)
SPACE_WIDTH = 12      # Ширина пробела между словами


class Prologue(arcade.View):
    def __init__(
        self,
        lang: str = "ru",
        file: str | Path = DEFAULT_FILE,
        font: str | Path = DEFAULT_FONT,
        font_name: str = "Press Start 2P",
    ):
        super().__init__()

        with open(file, "r", encoding="utf-8") as csvfile:
            csv_reader = csv.reader(csvfile, delimiter=",")
            self.data = list(csv_reader)[1:]

        self.lang = 1 if lang == "ru" else 2
        self.index = 0
        arcade.load_font(str(font))
        self.font = font_name

        self.image = arcade.SpriteList()
        self.texts: list[Text] = []  # Список объектов Text (по одному на слово)

        # Координаты для размещения слов
        self.cur_x = TEXT_POS[0]
        self.cur_y = TEXT_POS[1]
        self.max_x = constants.WINDOW_WIDTH - TEXT_POS[0]

        # Очередь слов для текущего фрагмента CSV
        self.words_queue: list[str] = []
        self.current_word = ""
        self.char_index = 0
        self.cur_color = arcade.color.WHITE

        self.text_timer = 0.0
        self.done = False

        # Инициализируем первую строку из CSV
        self._load_row_into_queue()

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
        return getattr(arcade.color, color.strip().upper(), arcade.color.WHITE)

    def _load_row_into_queue(self):
        text_data, color, clear_screen, _ = self.get_cur_row()

        if clear_screen:
            self.texts.clear()
            self.cur_x = TEXT_POS[0]
            self.cur_y = TEXT_POS[1]

        self.cur_color = color
        self.words_queue = text_data.replace("\\n", " \n ").split(" ")
        self.words_queue = [w for w in self.words_queue if w != ""]
        self._prepare_next_word()

    def _prepare_next_word(self) -> bool:
        """Берет следующее слово из очереди и вычисляет его позицию с учетом переноса."""
        while self.words_queue:
            word = self.words_queue.pop(0)

            # Если встретили явный перенос строки
            if word == "\n":
                self.cur_x = TEXT_POS[0]
                self.cur_y -= LINE_HEIGHT
                continue

            # Заранее создаем объект со всем словом, чтобы узнать его точную ширину
            temp_text = Text(
                word,
                self.cur_x,
                self.cur_y,
                font_name=self.font,
                font_size=FONT_SIZE,
                color=self.cur_color,
            )
            word_width = temp_text.content_width

            # Если слово не помещается в текущую строку — переносим на новую
            if self.cur_x + word_width > self.max_x and self.cur_x > TEXT_POS[0]:
                self.cur_x = TEXT_POS[0]
                self.cur_y -= LINE_HEIGHT
                temp_text.x = self.cur_x
                temp_text.y = self.cur_y

            # Сдвигаем курсор X для следующего слова (ширина текущего + пробел)
            self.cur_x += word_width + SPACE_WIDTH

            # Очищаем текст объекта для эффекта печатной машинки
            temp_text.text = ""
            self.texts.append(temp_text)

            self.current_word = word
            self.char_index = 0
            return True

        return False

    def next_row(self):
        self.index += 1
        if self.index >= len(self.data):
            self.index = len(self.data) - 1
            self.done = True
            return
        self._load_row_into_queue()

    def on_draw(self):
        self.clear()
        for t in self.texts:
            t.draw()
        self.image.draw()

    def on_update(self, delta_time: float):
        if self.done:
            return

        self.text_timer += delta_time
        if self.text_timer < TEXT_DELAY:
            return
        self.text_timer = 0.0

        # Печатаем текущее слово по буквам
        if self.char_index < len(self.current_word):
            self.texts[-1].text += self.current_word[self.char_index]
            self.char_index += 1
        else:
            # Слово допечатано: берем следующее слово или следующую строку CSV
            if not self._prepare_next_word():
                self.next_row()


if __name__ == "__main__":
    window = arcade.Window(
        width=constants.WINDOW_WIDTH,
        height=constants.WINDOW_HEIGHT,
        title=constants.WINDOW_TITLE,
    )
    pl = Prologue("en")
    window.show_view(pl)
    arcade.run()
