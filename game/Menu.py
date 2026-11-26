import pygame
from game.const import COLOR_PINK, COLOR_WHITE, WIN_WIDTH


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load("./images/fase1_menu.png")
        self.surf = pygame.transform.scale(self.surf, (576, 324))
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        pygame.mixer_music.load("./sound/musica_menu.ogg")
        pygame.mixer_music.play(-1)
        pygame.mixer.music.set_volume(0.1)
        while True:
            self.window.blit(source=self.surf, dest=self.rect)

            panel = pygame.Surface((340, 90), pygame.SRCALPHA)
            panel.fill((0, 0, 0, 170))
            self.window.blit(panel, panel.get_rect(center=(WIN_WIDTH / 2, 270)))
            self.draw_text(32, "DATA RUNNER", COLOR_PINK, ((WIN_WIDTH / 2), 60))
            self.draw_text(15, "ESC - Exit", COLOR_WHITE, ((WIN_WIDTH / 2), 245))
            self.draw_text(15, "SPACE - Start", COLOR_WHITE, ((WIN_WIDTH / 2), 270))
            self.draw_text(15, "W / A / S / D - Move", COLOR_WHITE, ((WIN_WIDTH / 2), 295))


            pygame.display.flip()

            #Check for events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit() #Close Window
                    quit() #end


    def draw_text(self, text_size: int, text: str, text_color: tuple, text_center: tuple):
        text_font: pygame.font.Font = pygame.font.Font('./fonts/PressStart2P-Regular.ttf', text_size)
        text_surf: pygame.Surface = text_font.render(text, True, text_color)
        text_rect: pygame.Rect = text_surf.get_rect(center=text_center)
        self.window.blit(source=text_surf, dest=text_rect)