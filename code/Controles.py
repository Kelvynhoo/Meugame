# ─── Controles.py ───────────────────────────────────────
import pygame
from code.Const import WIN_WIDTH, WIN_HEIGHT, FPS, C_AMARELO, C_BRANCO, C_CINZA, C_VERMELHO, CONTROLS


def nome_tecla(key: int) -> str:
    """Retorna o nome legível de uma tecla pygame."""
    nomes = {
        pygame.K_LEFT: '← Esquerda', pygame.K_RIGHT: '→ Direita',
        pygame.K_UP: '↑ Cima', pygame.K_DOWN: '↓ Baixo',
        pygame.K_SPACE: 'Espaço', pygame.K_RETURN: 'Enter',
        pygame.K_a: 'A', pygame.K_b: 'B', pygame.K_c: 'C', pygame.K_d: 'D',
        pygame.K_e: 'E', pygame.K_f: 'F', pygame.K_g: 'G', pygame.K_h: 'H',
        pygame.K_i: 'I', pygame.K_j: 'J', pygame.K_k: 'K', pygame.K_l: 'L',
        pygame.K_m: 'M', pygame.K_n: 'N', pygame.K_o: 'O', pygame.K_p: 'P',
        pygame.K_q: 'Q', pygame.K_r: 'R', pygame.K_s: 'S', pygame.K_t: 'T',
        pygame.K_u: 'U', pygame.K_v: 'V', pygame.K_w: 'W', pygame.K_x: 'X',
        pygame.K_y: 'Y', pygame.K_z: 'Z',
    }
    return nomes.get(key, pygame.key.name(key).upper())


class Controles:
    def __init__(self, window: pygame.Surface):
        self.window = window
        self.ft = pygame.font.SysFont('Arial', 38, bold=True)
        self.fm = pygame.font.SysFont('Arial', 22)
        self.fp = pygame.font.SysFont('Arial', 19)

    def show(self):
        clock = pygame.time.Clock()
        keys = list(CONTROLS.keys())
        selecionado = 0        # qual ação está selecionada
        aguardando_tecla = False  # True = esperando o jogador apertar a nova tecla

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit

                if event.type == pygame.KEYDOWN:
                    if aguardando_tecla:
                        # Não permite ESC, ENTER ou teclas já usadas
                        if event.key == pygame.K_ESCAPE:
                            aguardando_tecla = False
                        elif event.key not in CONTROLS.values():
                            CONTROLS[keys[selecionado]] = event.key
                            aguardando_tecla = False
                    else:
                        if event.key == pygame.K_UP:
                            selecionado = (selecionado - 1) % len(keys)
                        elif event.key == pygame.K_DOWN:
                            selecionado = (selecionado + 1) % len(keys)
                        elif event.key == pygame.K_RETURN:
                            aguardando_tecla = True
                        elif event.key == pygame.K_ESCAPE:
                            return  # volta ao menu

            # fundo
            self.window.fill((10, 10, 30))

            # título
            txt = self.ft.render('🎮  CONTROLES', True, C_AMARELO)
            self.window.blit(txt, txt.get_rect(center=(WIN_WIDTH//2, 45)))
            pygame.draw.line(self.window, C_AMARELO,
                             (WIN_WIDTH//2-300, 70), (WIN_WIDTH//2+300, 70), 1)

            # cabeçalho
            for cx, label in [(WIN_WIDTH//2-150, 'AÇÃO'), (WIN_WIDTH//2+130, 'TECLA')]:
                t = self.fm.render(label, True, C_AMARELO)
                self.window.blit(t, t.get_rect(center=(cx, 90)))
            pygame.draw.line(self.window, C_CINZA,
                             (WIN_WIDTH//2-300, 105), (WIN_WIDTH//2+300, 105), 1)

            # linhas de controle
            for i, acao in enumerate(keys):
                y = 125 + i * 48
                sel = (i == selecionado)

                # fundo da linha selecionada
                if sel:
                    s = pygame.Surface((600, 40), pygame.SRCALPHA)
                    cor_fundo = (255, 210, 30, 40) if not aguardando_tecla else (220, 50, 50, 50)
                    pygame.draw.rect(s, cor_fundo, (0,0,600,40), border_radius=6)
                    self.window.blit(s, (WIN_WIDTH//2-300, y-10))

                cor = C_AMARELO if sel else C_BRANCO

                # nome da ação
                t = self.fp.render(acao, True, cor)
                self.window.blit(t, t.get_rect(midleft=(WIN_WIDTH//2-280, y)))

                # tecla atual
                if sel and aguardando_tecla:
                    tecla_txt = '>>> aperte a nova tecla <<<'
                    cor_t = C_VERMELHO
                else:
                    tecla_txt = nome_tecla(CONTROLS[acao])
                    cor_t = cor

                # caixa da tecla
                pygame.draw.rect(self.window, (40,40,80),
                                 (WIN_WIDTH//2+60, y-14, 180, 30), border_radius=6)
                pygame.draw.rect(self.window, cor_t,
                                 (WIN_WIDTH//2+60, y-14, 180, 30), 1, border_radius=6)
                t2 = self.fp.render(tecla_txt, True, cor_t)
                self.window.blit(t2, t2.get_rect(center=(WIN_WIDTH//2+150, y)))

            # rodapé
            dicas = [
                '↑ ↓ → selecionar    ENTER → trocar tecla    ESC → voltar',
                'A tecla escolhida não pode já estar em uso.',
            ]
            for i, d in enumerate(dicas):
                t = self.fp.render(d, True, C_CINZA)
                self.window.blit(t, t.get_rect(center=(WIN_WIDTH//2, WIN_HEIGHT - 45 + i*22)))

            pygame.display.flip()
            clock.tick(FPS)
