# ─── Plataforma.py ──────────────────────────────────────
import pygame
from code.Entity import Entity
from code.Const import C_MARROM, C_MARROM2, C_VERDE


class Plataforma(Entity):
    def __init__(self, position: tuple, size: tuple):
        self.size = size
        super().__init__('platform', position, size)
        self.rect = pygame.Rect(position[0], position[1], size[0], size[1])

    def _draw_fallback(self, size):
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.rect(surf, C_MARROM,  (0, 0, size[0], size[1]), border_radius=5)
        pygame.draw.rect(surf, C_MARROM2, (0, 0, size[0], 6),       border_radius=5)
        pygame.draw.rect(surf, C_VERDE,   (0, 0, size[0], 4),       border_radius=5)
        return surf

    def update(self):
        pass  # plataformas são estáticas
