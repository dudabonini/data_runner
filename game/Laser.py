import random
from game.Entity import Entity
import pygame
from game.const import ENTITY_SPEED, WIN_WIDTH, WIN_HEIGHT


class Laser(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        largura, altura = self.surf.get_size()
        self.surf = pygame.transform.scale(self.surf, (int(largura * 1.5), int(altura * 1.5)))
        self.rect = self.surf.get_rect(left=position[0], top=position[1])

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]
        if self.rect.right < 0:
            self.reset()

    def reset(self):
        self.rect.left = WIN_WIDTH + random.randint(0, 200)
        self.rect.centery = random.randint(20, WIN_HEIGHT - 20)
