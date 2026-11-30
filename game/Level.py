import sys

import pygame

from game.EntityFactory import EntityFactory
from game.Entity import Entity
from game.const import COLOR_WHITE, COLOR_PINK, COLOR_GREEN, WIN_WIDTH, WIN_HEIGHT


class Level:
    #Define a classe Level, que representa um nível do jogo. Ela é responsável por gerenciar os elementos do nível, como o drone, os lasers e os cristais, além de controlar a lógica do jogo, como colisões e pontuação.
    def __init__(self, window, name, game_option):
        self.window = window
        self.name = name
        self.game_option = game_option
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(name))

        n_lasers = 3

        self.drone = EntityFactory.get_entity('drone')
        self.lasers = [EntityFactory.get_entity('laser') for i in range(n_lasers)]
        self.crystal = EntityFactory.get_entity('Crystal')
        self.entity_list.append(self.drone)
        self.entity_list.extend(self.lasers)
        self.entity_list.append(self.crystal)

        self.lives = 3
        self.packets = 0
        self.goal = 10 if name == 'fase1' else 15

    def run(self):
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)
            for entity in self.entity_list:
                self.window.blit(source=entity.surf, dest=entity.rect)
                entity.move()

            self.check_collisions()
            self.draw_hud()
            pygame.display.flip()

            # placar contendo: vidas, dados coletados e meta para vencer a fase. Se o jogador coletar todos os dados, ele vence a fase e é direcionado para a tela de vitória. Se o jogador perder todas as vidas, ele perde a fase e é direcionado para a tela de derrota.
            if self.packets >= self.goal:
                if self.name == 'fase2':
                    self.end_screen('ACESSO CONCEDIDO', COLOR_GREEN)
                else:
                    self.end_screen('FASE 1 COMPLETA', COLOR_GREEN)
                return True
            if self.lives <= 0:
                self.end_screen('SISTEMA DETECTOU VOCE', (255, 50, 70))
                return False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

    def check_collisions(self):
        #confere colisoes entre drone e lasers e entre drone e cristal. Se houver colisão com laser, o jogador perde uma vida e o laser é resetado. Se houver colisão com cristal, o jogador ganha um pacote de dados
        hitbox = self.drone.rect.inflate(-30, -20)
        for laser in self.lasers:
            if hitbox.colliderect(laser.rect):
                self.lives -= 1
                laser.reset()
        if hitbox.colliderect(self.crystal.rect):
            self.packets += 1
            self.crystal.reset()

    def draw_hud(self):
        #desenha as vidas e a barra de download na tela
        self.level_text(10, f'VIDAS: {self.lives}', COLOR_WHITE, (10, 10))
        bar_x, bar_y, bar_w, bar_h = 10, 30, 160, 10
        pygame.draw.rect(self.window, COLOR_WHITE, (bar_x - 1, bar_y - 1, bar_w + 2, bar_h + 2), 1)
        fill = int(bar_w * min(self.packets, self.goal) / self.goal)
        pygame.draw.rect(self.window, COLOR_PINK, (bar_x, bar_y, fill, bar_h))
        self.level_text(8, f'{self.packets}/{self.goal}', COLOR_WHITE, (bar_x + bar_w + 8, bar_y + 1))

    def end_screen(self, text: str, color: tuple):
        #desenha a tela de fim de fase, com o texto passado como argumento e a cor correspondente. A tela é exibida até que o jogador pressione a tecla ENTER, momento em que a função retorna e o jogo continua.
        overlay = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.window.blit(overlay, (0, 0))
        self.level_text(16, text, color, (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 10), center=True)
        self.level_text(10, 'APERTE ENTER', COLOR_WHITE, (WIN_WIDTH / 2, WIN_HEIGHT / 2 + 30), center=True)
        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    return

    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple, center: bool = False):
        #desenha o texto na tela, com o tamanho, cor e posição passados como argumentos. Se center for True, o texto é centralizado na posição passada, caso contrário, ele é desenhado a partir da posição passada.
        text_font = pygame.font.Font('./fonts/PressStart2P-Regular.ttf', text_size)
        text_surf = text_font.render(text, True, text_color)
        if center:
            text_rect = text_surf.get_rect(center=text_pos)
        else:
            text_rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)