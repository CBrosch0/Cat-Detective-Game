"""The game, async for web w/ pygbag"""

import asyncio

import pygame as pg
from constants import WINDOW_HEIGHT, WINDOW_WIDTH


class Game:
    def __init__(self) -> None:
        pg.init()
        pg.display.set_caption("Cat Detective Moving Demo")

        self.display_surface = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.display_surface.fill("salmon4")
        self.clock = pg.time.Clock()

    def run(self) -> bool:
        # dt = self.clock.tick(60) / 1000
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
