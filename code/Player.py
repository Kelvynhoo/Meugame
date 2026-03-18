# ─── Player.py ──────────────────────────────────────────
import math
import pygame
from code.Entity import Entity
from code.Const import (C_AZUL, C_PRETO, C_BRANCO, C_VERMELHO,
                        VELOCIDADE_PULO, GRAVIDADE,
                        PLAYER_KEY_LEFT, PLAYER_KEY_RIGHT, PLAYER_KEY_JUMP,
                        PLAYER_KEY_LEFT2, PLAYER_KEY_RIGHT2, PLAYER_KEY_JUMP2,
                        ENTITY_SPEED, WIN_WIDTH)


class Player(Entity):
    def __init__(self, position: tuple):
        self.vx = 0
        self.vy = 0
        self.no_chao   = False
        self.pulo_seguro = 0
        self.pulo_buffer = 0
        self.vidas     = 3
        self.invencivel = 0
        self.piscar    = 0
        self.score     = 0
        super().__init__('player', position, (36, 50))
        self.rect = self.surf.get_rect(midbottom=position)

    def _draw_fallback(self, size):
        w, h = size
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(surf, C_AZUL, (6, 18, 24, 28), border_radius=6)
        pygame.draw.circle(surf, (255, 200, 140), (18, 13), 13)
        pygame.draw.circle(surf, C_PRETO, (13, 11), 3)
        pygame.draw.circle(surf, C_PRETO, (23, 11), 3)
        pygame.draw.circle(surf, C_BRANCO, (14, 10), 1)
        pygame.draw.circle(surf, C_BRANCO, (24, 10), 1)
        pygame.draw.arc(surf, C_PRETO, (12, 13, 12, 7), math.pi, 2*math.pi, 2)
        pygame.draw.rect(surf, (40, 80, 160), (7, 44, 10, 6), border_radius=3)
        pygame.draw.rect(surf, (40, 80, 160), (19, 44, 10, 6), border_radius=3)
        return surf

    def handle_input(self, teclas):
        self.vx = 0
        left  = teclas[PLAYER_KEY_LEFT]  or teclas[PLAYER_KEY_LEFT2]
        right = teclas[PLAYER_KEY_RIGHT] or teclas[PLAYER_KEY_RIGHT2]
        jump  = teclas[PLAYER_KEY_JUMP]  or teclas[PLAYER_KEY_JUMP2]
        if left:  self.vx = -ENTITY_SPEED['Player']
        if right: self.vx =  ENTITY_SPEED['Player']
        if jump:  self.pulo_buffer = 8
        if self.pulo_buffer > 0 and self.pulo_seguro > 0:
            self.vy = VELOCIDADE_PULO
            self.pulo_buffer = 0
            self.pulo_seguro = 0
            return True  # sinaliza pulo (para tocar som)
        return False

    def update(self, plataformas):
        self.vy = min(self.vy + GRAVIDADE, 20)

        self.rect.x += int(self.vx)
        self.rect.x = max(0, min(WIN_WIDTH - self.rect.width, self.rect.x))
        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if self.vx > 0: self.rect.right = p.rect.left
                elif self.vx < 0: self.rect.left  = p.rect.right

        self.rect.y += int(self.vy)
        self.no_chao = False
        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.no_chao = True
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0

        self.pulo_seguro = 8 if self.no_chao else max(0, self.pulo_seguro - 1)
        self.pulo_buffer = max(0, self.pulo_buffer - 1)
        if self.invencivel > 0: self.invencivel -= 1
        self.piscar = (self.piscar + 1) % 10

    def take_damage(self) -> bool:
        """Retorna True se dano foi aplicado."""
        if self.invencivel == 0:
            self.vidas -= 1
            self.invencivel = 90
            self.vy = -8
            return True
        return False

    def draw(self, window):
        if self.invencivel > 0 and self.piscar < 5:
            return
        window.blit(self.surf, self.rect)
