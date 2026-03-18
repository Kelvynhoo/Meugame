# ─── Menu.py ────────────────────────────────────────────
import math
import os
import pygame
from code.Const import (WIN_WIDTH, WIN_HEIGHT, FPS,
                        C_AMARELO, C_CINZA, C_VERDE_ESCURO, C_ROXO,
                        ASSET_DIR, MENU_OPTION)
from code.Sons import play


class Menu:
    def __init__(self, window: pygame.Surface, sons, melhor_score: int = 0):
        self.window = window
        self.sons   = sons
        self.melhor = melhor_score
        self.ft     = pygame.font.SysFont('Arial', 56, bold=True)
        self.fg     = pygame.font.SysFont('Arial', 36, bold=True)
        self.fm     = pygame.font.SysFont('Arial', 24)
        self.fp     = pygame.font.SysFont('Arial', 18)
        # background do menu
        bg_path = os.path.join(ASSET_DIR, 'MenuBg.png')
        self.bg = pygame.image.load(bg_path).convert() if os.path.exists(bg_path) else None

    def _txt(self, msg, fonte, cor, x, y):
        s = fonte.render(msg, True, cor)
        r = s.get_rect(center=(x, y))
        self.window.blit(s, r)

    def run(self) -> str:
        self.sons.musica_menu()
        t = 0
        clock = pygame.time.Clock()
        while True:
            t += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        play(self.sons.select)  # som de confirmação
                        self.sons.parar()
                        return MENU_OPTION[0]
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit(); raise SystemExit

            # fundo
            if self.bg:
                self.window.blit(self.bg, (0, 0))
            else:
                for y in range(WIN_HEIGHT):
                    r = abs(int(10 + 20*math.sin(math.radians(t + y//3))))
                    pygame.draw.line(self.window, (min(r,255), min(r+20,255), min(80+r,255)), (0, y), (WIN_WIDTH, y))

            # título
            pulse = int(3 * math.sin(math.radians(t*3)))
            s = pygame.Surface((460, 85), pygame.SRCALPHA)
            pygame.draw.rect(s, (*C_ROXO, 210), (0, 0, 460, 85), border_radius=18)
            self.window.blit(s, (WIN_WIDTH//2 - 230, 95 + pulse))
            self._txt('MEU GAME', self.ft, C_AMARELO, WIN_WIDTH//2, 140+pulse)

            # botão jogar
            brilho = 200 + int(55*math.sin(math.radians(t*4)))
            pygame.draw.rect(self.window, C_VERDE_ESCURO,
                             (WIN_WIDTH//2-150, 225, 300, 60), border_radius=14)
            self._txt('▶  JOGAR  [ENTER]', self.fg, (brilho, 255, brilho), WIN_WIDTH//2, 255)

            # controles (requisito do trabalho)
            s2 = pygame.Surface((440, 180), pygame.SRCALPHA)
            pygame.draw.rect(s2, (20, 20, 40, 210), (0, 0, 440, 180), border_radius=12)
            self.window.blit(s2, (WIN_WIDTH//2-220, 305))
            self._txt('🎮  CONTROLES', self.fm, C_AMARELO, WIN_WIDTH//2, 328)
            controles = [
                '← / → ou A / D  →  Mover',
                'ESPAÇO / W / ↑   →  Pular',
                'Pule nos inimigos → elimine!',
                'Colete moedas → próximo nível',
                'ESC → Pausar / Menu',
            ]
            for i, linha in enumerate(controles):
                self._txt(linha, self.fp, C_CINZA, WIN_WIDTH//2, 355 + i*25)

            self._txt(f'Melhor: {self.melhor:05d}', self.fm, C_AMARELO, WIN_WIDTH//2, 500)
            pygame.display.flip()
            clock.tick(FPS)
