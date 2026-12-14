from objects.player import Player


class Scene:
    def __init__(self) -> None:
        self.player = Player()

    def update(self, dt):
        self.player.update(dt)

    def draw(self):
        self.player.draw()
