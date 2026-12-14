"""The game, async for web w/ pygbag"""

import asyncio

import pygame as pg
from constants import WINDOW_HEIGHT, WINDOW_WIDTH
from scene import Scene


class Game:
    def __init__(self) -> None:
        pg.init()
        pg.display.set_caption("Cat Detective Moving Demo")

        self.display_surface = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pg.time.Clock()

        self.scene = Scene()

    def run(self) -> bool:
        dt = self.clock.tick(60) / 1000

        self.scene.update(dt)

        self.display_surface.fill("salmon4")
        self.scene.draw()
        pg.display.update()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                return False
        return True


async def main():
    game = Game()
    running = True

    while running:
        running = game.run()
        await asyncio.sleep(
            0
        )  # This line is critical; ensure you keep the sleep time at 0

    pg.quit()


if __name__ == "__main__":
    asyncio.run(main())
