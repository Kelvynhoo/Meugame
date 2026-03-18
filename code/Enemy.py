# ─── Enemy.py ───────────────────────────────────────────
import math
import pygame
from code.Entity import Entity
from code.Const import C_VERMELHO, C_AMARELO, C_PRETO, GRAVIDADE, ENTITY_SPEED, WIN_HEIGHT


class Enemy(Entity):
    def __init__(self, position: tuple, plat_x: int, plat_largura: int, velocidade: float = 2.0):
        self.vx = velocidade
        self.vy = 0.0
        self.borda_esq = plat_x
        self.borda_dir = plat_x + plat_largura - 38
        self.anim = 0
        super().__init__('enemy', position, (38, 42))
        self.rect = self.surf.get_rect(topleft=position)

    def _draw_fallback(self, size):
        w, h = size
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.ellipse(surf, C_VERMELHO, (2, 16, 34, 26))
        pygame.draw.circle(surf, C_VERMELHO, (19, 13), 14)
        pygame.draw.circle(surf, C_AMARELO, (13, 11), 5)
        pygame.draw.circle(surf, C_AMARELO, (25, 11), 5)
        pygame.draw.circle(surf, C_PRETO,   (14, 12), 3)
        pygame.draw.circle(surf, C_PRETO,   (26, 12), 3)
        pygame.draw.line(surf, C_PRETO, (9, 6),  (17, 9), 3)
        pygame.draw.line(surf, C_PRETO, (21, 9), (29, 6), 3)
        pygame.draw.arc(surf, C_PRETO, (11, 16, 16, 8), 0, math.pi, 2)
        return surf

    def update(self, plataformas):
        self.anim = (self.anim + 4) % 360
        self.vy = min(self.vy + GRAVIDADE, 20)
        self.rect.y += int(self.vy)
        for p in plataformas:
            if self.rect.colliderect(p.rect) and self.vy > 0:
                self.rect.bottom = p.rect.top
                self.vy = 0
        self.rect.x += int(self.vx)
        if self.rect.left <= self.borda_esq or self.rect.right >= self.borda_dir + 38:
            self.vx *= -1

    def draw(self, window):
        surf = pygame.transform.flip(self.surf, self.vx < 0, False)
        offset = int(4 * math.sin(math.radians(self.anim)))
        window.blit(surf, self.rect)
        # pernas animadas (só no fallback — se tiver PNG ignora)
        x, y = self.rect.x, self.rect.y
        pygame.draw.rect(window, (180, 30, 30), (x+6,  y+40, 10, 6+offset), border_radius=3)
        pygame.draw.rect(window, (180, 30, 30), (x+22, y+40, 10, 6-offset), border_radius=3)
