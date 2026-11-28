import pygame

from game.EntityFactory import EntityFactory
from game.Entity import Entity


class Level:
    def __init__(self, window, name, game_option):
        self.window = window
        self.name = name
        self.game_option = game_option
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('fase1'))

    def run(self):
        while True: 
            for entity in self.entity_list:
                self.window.blit(source=entity.surf, dest=entity.rect)
                entity.move()
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
        
