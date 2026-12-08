import arcade
import csv


class Prologue(arcade.Scene):
    def __init__(
            self,
            lang: str = "ru",
            file: str='../../assets/lore/story.csv',
            font: str = '../../assets/fonts/story_font.ttf'
    ):
        super().__init__()

        with open(file, 'r', encoding='utf-8') as csvfile:
            csv_reader = csv.reader(csvfile, delimiter=',')
            self.data = list(csv_reader)[1:]

        self.lang = 1 if lang == "ru" else 2
        self.index = 0
        arcade.load_font(font)
        self.font = font.split('/')[-1].split('.')[0]

    def get_cur_row(self) -> tuple[str, arcade.color.Color, bool, str, int]:
        return (
            self.data[self.index][self.lang],
            self.get_color(self.data[self.index][3]),
            bool(self.data[self.index][4]),
            self.data[self.index][5],
            int(self.data[self.index][6]),
        )

    @staticmethod
    def get_color(color):
        match color:
            case 'red':
                return arcade.color.RED
            case 'yellow':
                return arcade.color.YELLOW
            case 'green':
                return arcade.color.GREEN
            case 'blue':
                return arcade.color.BLUE
            case 'cyan':
                return arcade.color.CYAN
            case 'white':
                return arcade.color.WHITE
            case 'pink':
                return arcade.color.PINK
            case _:
                return arcade.color.BLACK

    def next_row(self):
        self.index += 1
        if self.index >= len(self.data):
            self.index = len(self.data) - 1


if __name__ == '__main__':
    pl = Prologue('en')
    print(pl.get_cur_row())
    pl.next_row()
    print(pl.get_cur_row())
