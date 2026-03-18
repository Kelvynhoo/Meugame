# ─── Score.py ───────────────────────────────────────────
import pygame
from code.Const import WIN_WIDTH, WIN_HEIGHT, FPS, C_AMARELO, C_BRANCO, C_CINZA
from code.DBProxy import DBProxy


class Score:
    def __init__(self, window: pygame.Surface):
        self.window = window
        self.ft = pygame.font.SysFont('Arial', 42, bold=True)
        self.fm = pygame.font.SysFont('Arial', 22)
        self.fp = pygame.font.SysFont('Arial', 19)

    def show(self):
        db = DBProxy('scores.db')
        top10 = db.retrieve_top10()
        db.close()
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                        return

            self.window.fill((10, 10, 30))
            txt = self.ft.render('🏆  RANKING  TOP 10', True, C_AMARELO)
            self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH // 2, 48)))
            pygame.draw.line(self.window, C_AMARELO, (WIN_WIDTH//2-300, 75), (WIN_WIDTH//2+300, 75), 1)

            for cx, label in [(WIN_WIDTH//2-240, 'POS'), (WIN_WIDTH//2-130, 'NOME'),
                               (WIN_WIDTH//2+80, 'SCORE'), (WIN_WIDTH//2+230, 'DATA')]:
                t = self.fm.render(label, True, C_AMARELO)
                self.window.blit(t, t.get_rect(center=(cx, 95)))
            pygame.draw.line(self.window, C_CINZA, (WIN_WIDTH//2-300, 110), (WIN_WIDTH//2+300, 110), 1)

            medalhas = ['🥇', '🥈', '🥉']
            if not top10:
                t = self.fp.render('Nenhum score salvo ainda!', True, C_CINZA)
                self.window.blit(t, t.get_rect(center=(WIN_WIDTH//2, 270)))
            else:
                for i, (name, score, date) in enumerate(top10):
                    y = 130 + i * 36
                    cor = [C_AMARELO, (192,192,192), (205,127,50)][i] if i < 3 else C_BRANCO
                    pos = medalhas[i] if i < 3 else f'{i+1}º'
                    if i % 2 == 0:
                        s = pygame.Surface((600, 32), pygame.SRCALPHA)
                        pygame.draw.rect(s, (255,255,255,15), (0,0,600,32), border_radius=4)
                        self.window.blit(s, (WIN_WIDTH//2-300, y-10))
                    for cx, val in [(WIN_WIDTH//2-240, pos), (WIN_WIDTH//2-130, name[:14]),
                                    (WIN_WIDTH//2+80, f'{score:05d}'), (WIN_WIDTH//2+230, date)]:
                        t = self.fp.render(str(val), True, cor)
                        self.window.blit(t, t.get_rect(center=(cx, y)))

            t = self.fp.render('ESC / ENTER → Voltar ao menu', True, C_CINZA)
            self.window.blit(t, t.get_rect(center=(WIN_WIDTH//2, WIN_HEIGHT - 25)))
            pygame.display.flip()
            clock.tick(FPS)
