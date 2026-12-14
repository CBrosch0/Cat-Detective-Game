import pygame as pg
from constants import WINDOW_HEIGHT, WINDOW_WIDTH


class Player(pg.sprite.Sprite):
    def __init__(self) -> None:
        self.display_surface = pg.display.get_surface()
        self.surf: pg.Surface = pg.Surface((75, 100))
        self.rect: pg.Rect = self.surf.get_rect(
            midbottom=(int(WINDOW_WIDTH / 2), WINDOW_HEIGHT)
        )

        self.dirx = 0

    def update(self, dt):
        keys = pg.key.get_pressed()
        dir = pg.math.clamp(
            int(keys[pg.K_d])
            + int(keys[pg.K_RIGHT])
            - int(keys[pg.K_a])
            - int(keys[pg.K_LEFT]),
            -1,
            1,
        )
        self.rect.midbottom += pg.Vector2((dir * 500 * dt, 0))

    def draw(self):
        if self.display_surface:
            self.display_surface.blit(self.surf, self.rect)
