# ─── Entity.py ──────────────────────────────────────────
# Classe base abstrata para todas as entidades do jogo.
# Player, Enemy, Moeda, Plataforma herdam daqui.

import os
from abc import ABC, abstractmethod
import pygame
from code.Const import ASSET_DIR


class Entity(ABC):
    def __init__(self, name: str, position: tuple, size: tuple = None):
        self.name = name
        img_path = os.path.join(ASSET_DIR, name + '.png')
        if os.path.exists(img_path):
            self.surf = pygame.image.load(img_path).convert_alpha()
            if size:
                self.surf = pygame.transform.scale(self.surf, size)
        else:
            self.surf = self._draw_fallback(size or (32, 32))
        self.rect = self.surf.get_rect(topleft=position)

    def _draw_fallback(self, size: tuple) -> pygame.Surface:
        """Subclasses sobrescrevem para desenhar o fallback."""
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.rect(surf, (180, 180, 180), (0, 0, *size), border_radius=4)
        return surf

    @abstractmethod
    def update(self, *args, **kwargs):
        pass

    def draw(self, window: pygame.Surface):
        window.blit(self.surf, self.rect)
