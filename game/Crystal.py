import random
from game.Entity import Entity
from game.const import ENTITY_SPEED, WIN_WIDTH, WIN_HEIGHT


class Crystal(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]
        if self.rect.right < 0:
            self.reset()

    def reset(self):
        self.rect.left = WIN_WIDTH + random.randint(0, 200)
        self.rect.centery = random.randint(20, WIN_HEIGHT - 20)