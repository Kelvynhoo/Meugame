# ─── Game.py ────────────────────────────────────────────
import pygame
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Sons  import Sons
from code.Menu  import Menu
from code.Level import Level


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption('Plataforma Aventura 🎮')
        self.sons = Sons()
        self.melhor_score = 0

    def _tela_game_over(self, score: int):
        clock = pygame.time.Clock()
        ft = pygame.font.SysFont('Arial', 56, bold=True)
        fg = pygame.font.SysFont('Arial', 36, bold=True)
        fm = pygame.font.SysFont('Arial', 24)
        for _ in range(240):
            for event in pygame.event.get():
                if event.type == pygame.QUIT: pygame.quit(); raise SystemExit
            s = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(s, (10,10,10,190), (0,0,WIN_WIDTH,WIN_HEIGHT))
            self.window.blit(s, (0,0))
            for fonte, msg, cor, y in [
                (ft, 'GAME OVER',                 (220,50,50),   200),
                (fg, f'Pontuação: {score:05d}',   (255,255,255), 280),
                (fg, f'Melhor:    {self.melhor_score:05d}', (255,210,30), 330),
                (fm, 'ENTER → Jogar de novo   |   ESC → Menu', (160,160,160), 420),
            ]:
                txt = fonte.render(msg, True, cor)
                self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, y)))
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_RETURN]: return 'jogar'
            if teclas[pygame.K_ESCAPE]: return 'menu'
            pygame.display.flip()
            clock.tick(60)
        return 'menu'

    def _tela_nivel(self, num: int, score: int):
        clock = pygame.time.Clock()
        fg = pygame.font.SysFont('Arial', 48, bold=True)
        fm = pygame.font.SysFont('Arial', 24)
        for frame in range(100):
            for event in pygame.event.get():
                if event.type == pygame.QUIT: pygame.quit(); raise SystemExit
            s = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(s, (10,30,10,220), (0,0,WIN_WIDTH,WIN_HEIGHT))
            self.window.blit(s, (0,0))
            for fonte, msg, cor, y in [
                (fg, f'NÍVEL {num-1} COMPLETO!', (60,180,60), 220),
                (fm, f'Pontuação: {score}',       (255,210,30),300),
                (fm, f'Preparando Nível {num}...', (160,160,160),360),
            ]:
                txt = fonte.render(msg, True, cor)
                self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, y)))
            barra = int(WIN_WIDTH * 0.6 * frame / 100)
            pygame.draw.rect(self.window, (80,80,80), (WIN_WIDTH//2-270, 410, int(WIN_WIDTH*0.6), 20), border_radius=10)
            pygame.draw.rect(self.window, (60,180,60), (WIN_WIDTH//2-270, 410, barra, 20), border_radius=10)
            pygame.display.flip()
            clock.tick(60)

    def run(self):
        while True:
            menu = Menu(self.window, self.sons, self.melhor_score)
            menu.run()

            score = 0
            for nivel in range(1, 10):   # até 9 níveis
                lv = Level(self.window, nivel, self.sons, score)
                resultado = lv.run()
                if resultado == -1:      # game over
                    self.melhor_score = max(self.melhor_score, score)
                    acao = self._tela_game_over(score)
                    break
                else:
                    score = resultado
                    self.melhor_score = max(self.melhor_score, score)
                    self._tela_nivel(nivel + 1, score)
            # volta ao while externo → menu
