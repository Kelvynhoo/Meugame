# ─── Game.py ────────────────────────────────────────────
import pygame
from datetime import datetime
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Sons import Sons
from code.Menu import Menu
from code.Level import Level
from code.DBProxy import DBProxy
from code.Score import Score
from code.Controles import Controles


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption('kelvyn Meu game 🎮')
        self.sons = Sons()
        self.melhor_score = 0

    def _pedir_nome(self, score: int):
        clock = pygame.time.Clock()
        fm = pygame.font.SysFont('Arial', 28, bold=True)
        fp = pygame.font.SysFont('Arial', 22)
        nome = ''
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and nome.strip():
                        db = DBProxy('scores.db')
                        db.save({'name': nome.strip(), 'score': score,
                                 'date': datetime.now().strftime('%d/%m/%Y')})
                        db.close()
                        return
                    elif event.key == pygame.K_BACKSPACE:
                        nome = nome[:-1]
                    elif len(nome) < 12 and event.unicode.isprintable():
                        nome += event.unicode

            s = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(s, (10,10,40,230), (0,0,WIN_WIDTH,WIN_HEIGHT))
            self.window.blit(s, (0,0))
            for fonte, msg, cor, y in [
                (fm, 'SALVAR PONTUAÇÃO',    (255,210,30),  170),
                (fp, f'Score: {score:05d}', (255,255,255), 230),
                (fp, 'Digite seu nome:',    (160,160,160), 290),
                (fm, nome + '|',            (255,255,255), 340),
                (fp, 'ENTER para salvar',   (100,200,100), 410),
            ]:
                txt = fonte.render(msg, True, cor)
                self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, y)))
            pygame.display.flip()
            clock.tick(60)

    def _tela_game_over(self, score: int):
        clock = pygame.time.Clock()
        ft = pygame.font.SysFont('Arial', 56, bold=True)
        fg = pygame.font.SysFont('Arial', 36, bold=True)
        fm = pygame.font.SysFont('Arial', 24)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN: return 'jogar'
                    if event.key == pygame.K_ESCAPE: return 'menu'

            s = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(s, (10,10,10,190), (0,0,WIN_WIDTH,WIN_HEIGHT))
            self.window.blit(s, (0,0))
            for fonte, msg, cor, y in [
                (ft, 'GAME OVER',                           (220,50,50),   200),
                (fg, f'Pontuação: {score:05d}',             (255,255,255), 280),
                (fg, f'Melhor:    {self.melhor_score:05d}', (255,210,30),  330),
                (fm, 'ENTER → Jogar de novo   |   ESC → Menu', (160,160,160), 420),
            ]:
                txt = fonte.render(msg, True, cor)
                self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, y)))
            pygame.display.flip()
            clock.tick(60)

    def _tela_nivel(self, num: int, score: int):
        clock = pygame.time.Clock()
        fg = pygame.font.SysFont('Arial', 48, bold=True)
        fm = pygame.font.SysFont('Arial', 24)
        for frame in range(100):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
            s = pygame.Surface((WIN_WIDTH, WIN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(s, (10,30,10,220), (0,0,WIN_WIDTH,WIN_HEIGHT))
            self.window.blit(s, (0,0))
            for fonte, msg, cor, y in [
                (fg, f'NÍVEL {num-1} COMPLETO!',  (60,180,60),   220),
                (fm, f'Pontuação: {score}',        (255,210,30),  300),
                (fm, f'Preparando Nível {num}...', (160,160,160), 360),
            ]:
                txt = fonte.render(msg, True, cor)
                self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, y)))
            barra = int(WIN_WIDTH * 0.6 * frame / 100)
            pygame.draw.rect(self.window, (80,80,80),  (WIN_WIDTH//2-270, 410, int(WIN_WIDTH*0.6), 20), border_radius=10)
            pygame.draw.rect(self.window, (60,180,60), (WIN_WIDTH//2-270, 410, barra, 20), border_radius=10)
            pygame.display.flip()
            clock.tick(60)

    def run(self):
        while True:
            menu = Menu(self.window, self.sons, self.melhor_score)
            opcao = menu.run()

            if opcao == 'SAIR':
                pygame.quit(); raise SystemExit

            elif opcao == 'RANKING':
                score_screen = Score(self.window)
                score_screen.show()
                continue  # volta ao menu

            elif opcao == 'CONTROLES':
                ctrl = Controles(self.window)
                ctrl.show()
                continue  # volta ao menu

            elif opcao == 'JOGAR':
                score = 0
                for nivel in range(1, 10):
                    lv = Level(self.window, nivel, self.sons, score)
                    resultado = lv.run()

                    if resultado == -1:  # game over
                        self.melhor_score = max(self.melhor_score, score)
                        self._pedir_nome(score)
                        self._tela_game_over(score)
                        break
                    else:               # passou de nível
                        score = resultado
                        self.melhor_score = max(self.melhor_score, score)
                        if nivel < 9:
                            self._tela_nivel(nivel + 1, score)
            # volta ao while → menu
