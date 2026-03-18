# ─── Menu.py ────────────────────────────────────────────
import math
import os
import pygame
from code.Const import (WIN_WIDTH, WIN_HEIGHT, FPS,
                        C_AMARELO, C_CINZA, C_ROXO, ASSET_DIR, MENU_OPTION)
from code.Sons import play


class Menu:
    def __init__(self, window: pygame.Surface, sons, melhor_score: int = 0):
        self.window = window
        self.sons   = sons
        self.melhor = melhor_score
        self.ft     = pygame.font.SysFont('Arial', 52, bold=True)
        self.fg     = pygame.font.SysFont('Arial', 30, bold=True)
        self.fm     = pygame.font.SysFont('Arial', 22)
        self.fp     = pygame.font.SysFont('Arial', 17)
        bg_path = os.path.join(ASSET_DIR, 'MenuBg.png')
        self.bg = pygame.image.load(bg_path).convert() if os.path.exists(bg_path) else None
        self.opcao = 0

    def _txt(self, msg, fonte, cor, x, y):
        s = fonte.render(msg, True, cor)
        self.window.blit(s, s.get_rect(center=(x, y)))

    def run(self) -> str:
        self.sons.musica_menu()
        t = 0
        clock = pygame.time.Clock()

        opcoes = [
            ('▶  JOGAR',      (30, 100, 30)),
            ('🏆  RANKING',   (20,  60, 120)),
            ('🎮  CONTROLES', (80,  40, 120)),
            ('✖  SAIR',       (100, 20,  20)),
        ]

        while True:
            t += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.opcao = (self.opcao - 1) % len(opcoes)
                        play(self.sons.select)
                    elif event.key == pygame.K_DOWN:
                        self.opcao = (self.opcao + 1) % len(opcoes)
                        play(self.sons.select)
                    elif event.key == pygame.K_RETURN:
                        play(self.sons.select)
                        self.sons.parar()
                        return MENU_OPTION[self.opcao]
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit(); raise SystemExit

            # fundo
            if self.bg:
                self.window.blit(self.bg, (0, 0))
            else:
                for y in range(WIN_HEIGHT):
                    r = abs(int(10 + 20 * math.sin(math.radians(t + y // 3))))
                    pygame.draw.line(self.window,
                                     (min(r,255), min(r+20,255), min(80+r,255)),
                                     (0, y), (WIN_WIDTH, y))

            # título
            pulse = int(3 * math.sin(math.radians(t * 3)))
            s = pygame.Surface((440, 80), pygame.SRCALPHA)
            pygame.draw.rect(s, (*C_ROXO, 210), (0, 0, 440, 80), border_radius=18)
            self.window.blit(s, (WIN_WIDTH//2 - 220, 55 + pulse))
            self._txt('MEU GAME', self.ft, C_AMARELO, WIN_WIDTH//2, 97 + pulse)

            # botões
            brilho = 200 + int(55 * math.sin(math.radians(t * 4)))
            for i, (label, cor_btn) in enumerate(opcoes):
                y_btn = 185 + i * 58
                sel = (i == self.opcao)
                cor_f = tuple(min(c+60,255) for c in cor_btn) if sel else cor_btn
                pygame.draw.rect(self.window, cor_f,
                                 (WIN_WIDTH//2-150, y_btn-22, 300, 46), border_radius=10)
                if sel:
                    pygame.draw.rect(self.window, C_AMARELO,
                                     (WIN_WIDTH//2-150, y_btn-22, 300, 46), 2, border_radius=10)
                cor_txt = (brilho, 255, brilho) if sel else (210, 210, 210)
                self._txt(label, self.fg, cor_txt, WIN_WIDTH//2, y_btn)

            self._txt('↑ ↓  navegar    ENTER  selecionar', self.fp, C_CINZA, WIN_WIDTH//2, 425)
            self._txt(f'Melhor score: {self.melhor:05d}', self.fm, C_AMARELO, WIN_WIDTH//2, 460)

            # controles rápidos no rodapé
            s2 = pygame.Surface((500, 70), pygame.SRCALPHA)
            pygame.draw.rect(s2, (20,20,40,190), (0,0,500,70), border_radius=10)
            self.window.blit(s2, (WIN_WIDTH//2-250, 478))
            self._txt('← → / A D : Mover   |   ESPAÇO / W : Pular', self.fp, C_CINZA, WIN_WIDTH//2, 498)
            self._txt('Pule nos inimigos para eliminar!  |  ESC : Sair', self.fp, C_CINZA, WIN_WIDTH//2, 520)

            pygame.display.flip()
            clock.tick(FPS)
