import sys

import pygame
from game.Level import Level
from game.Menu import Menu
from game.const import MENU_OPTION, WIN_WIDTH, WIN_HEIGHT

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))

    def run(self, ): 
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return == MENU_OPTION[0]:
                level1 = Level(self.window, 'fase1', menu_return)
                venceu = level1.run()
                if venceu:
                    level2 = Level(self.window, 'fase2', menu_return)
                    level2.run()
            elif menu_return == MENU_OPTION[1]:
                pygame.quit()
                sys.exit()   #end game
            else:
                print("Invalid option")
           

       

