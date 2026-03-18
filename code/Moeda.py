# ─── Moeda.py ───────────────────────────────────────────
import math
import pygame
from code.Entity import Entity
from code.Const import C_AMARELO, C_LARANJA, C_PRETO


class Moeda(Entity):
    def __init__(self, position: tuple):
        self.anim = 0
        super().__init__('coin', position, (20, 20))

    def _draw_fallback(self, size):
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.circle(surf, C_AMARELO, (10, 10), 9)
        pygame.draw.circle(surf, C_LARANJA, (10, 10), 9, 2)
        return surf

    def update(self):
        self.anim = (self.anim + 3) % 360

    def draw(self, window):
        r = int(9 + 2 * math.sin(math.radians(self.anim)))
        cx, cy = self.rect.centerx, self.rect.centery
        pygame.draw.circle(window, C_AMARELO, (cx, cy), r)
        pygame.draw.circle(window, C_LARANJA, (cx, cy), r, 2)
