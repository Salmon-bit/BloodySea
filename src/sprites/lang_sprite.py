import typing

import arcade


class LangSprite(arcade.Sprite):
    def __init__(
        self,
        normal_texture: str,
        hover_texture: str,
        scale: float | arcade.types.Point2 = 1,
        center_x: float = 0,
        center_y: float = 0,
        angle: float = 0,
        **kwargs: typing.Any,
    ) -> None:
        super().__init__(None, scale, center_x, center_y, angle, **kwargs)

        self.normal_texture = arcade.load_texture(normal_texture)
        self.hover_texture = arcade.load_texture(hover_texture)

        self.texture = self.normal_texture

    def hover(self, state=True):
        if state:
            self.texture = self.hover_texture
        else:
            self.texture = self.normal_texture
