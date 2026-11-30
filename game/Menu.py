import pygame
import sys
from game.const import COLOR_GREEN, COLOR_WHITE,COLOR_PINK, WIN_WIDTH, MENU_OPTION


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load("./images/fase1_menu.png")
        self.surf = pygame.transform.scale(self.surf, (576, 324))
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load("./sound/musica_menu.ogg")
        pygame.mixer_music.play(-1)
  
        while True:
            self.window.blit(source=self.surf, dest=self.rect)

            panel = pygame.Surface((340, 90), pygame.SRCALPHA)
            panel.fill((0, 0, 0, 170))
            self.window.blit(panel, panel.get_rect(center=(WIN_WIDTH / 2, 270)))
            self.draw_text(32, "DATA RUNNER", COLOR_WHITE, ((WIN_WIDTH / 2), 60))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.draw_text(16, MENU_OPTION[i], COLOR_PINK, ((WIN_WIDTH / 2), 245 + i * 25))
                else:
                    self.draw_text(16, MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH / 2), 245 + i * 25))

            pygame.display.flip()

            #Check for events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit() #Close Window
                    sys.exit() #end
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0
                    elif event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    if event.key ==pygame.K_RETURN:
                        return MENU_OPTION[menu_option]

            


    def draw_text(self, text_size: int, text: str, text_color: tuple, text_center: tuple):
        text_font: pygame.font.Font = pygame.font.Font('./fonts/PressStart2P-Regular.ttf', text_size)
        text_surf: pygame.Surface = text_font.render(text, True, text_color)
        text_rect: pygame.Rect = text_surf.get_rect(center=text_center)
        self.window.blit(source=text_surf, dest=text_rect)