# ─── Level.py ───────────────────────────────────────────
import random
import math
import os
import pygame
from code.Const import (WIN_WIDTH, WIN_HEIGHT, FPS,
                        C_BRANCO, C_AMARELO, C_CINZA, C_VERMELHO,
                        ENTITY_SCORE, ASSET_DIR)
from code.Player import Player
from code.Enemy  import Enemy
from code.Moeda  import Moeda
from code.Plataforma import Plataforma
from code.Sons import play


class Particula:
    def __init__(self, x, y, cor):
        self.x, self.y = x + random.uniform(-8,8), y + random.uniform(-8,8)
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-5, -1)
        self.vida = random.randint(20, 40)
        self.vida_max = self.vida
        self.cor = cor
        self.r = random.randint(3, 7)

    def update(self):
        self.x += self.vx; self.y += self.vy
        self.vy += 0.15;    self.vida -= 1

    def draw(self, surf):
        alpha = int(255 * self.vida / self.vida_max)
        s = pygame.Surface((self.r*2, self.r*2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.cor, alpha), (self.r, self.r), self.r)
        surf.blit(s, (int(self.x - self.r), int(self.y - self.r)))


class Level:
    _LAYOUTS = {
        1: [(100,420,160),(320,360,140),(520,300,160),(720,240,160),(200,250,120),(450,190,120)],
        2: [(80,420,130),(260,360,120),(440,300,130),(640,250,120),(820,200,120),(150,220,110),(380,170,100),(600,130,110)],
        3: [(60,430,110),(200,370,100),(360,310,110),(520,260,100),(680,210,110),(840,160,100),(120,200,100),(310,150,100),(530,110,90)],
    }
    _BG_CACHE = {}

    def __init__(self, window: pygame.Surface, num: int, sons, score: int = 0):
        self.window = window
        self.num    = num
        self.sons   = sons
        self.score  = score
        self.fp     = pygame.font.SysFont('Arial', 18)
        self.fm     = pygame.font.SysFont('Arial', 24)
        self._build()
        self._load_bg()
        self.estrelas = [(random.randint(0, WIN_WIDTH), random.randint(0, WIN_HEIGHT//2),
                          random.randint(1,3)) for _ in range(80)]

    def _load_bg(self):
        idx = (self.num - 1) % 3 + 1
        key = f'background{idx}'
        if key not in Level._BG_CACHE:
            p = os.path.join(ASSET_DIR, f'background{idx}.png')
            Level._BG_CACHE[key] = pygame.image.load(p).convert() if os.path.exists(p) else None
        self.bg = Level._BG_CACHE[key]

    def _build(self):
        layout = Level._LAYOUTS.get(self.num, Level._LAYOUTS[3])
        self.plataformas = [Plataforma((0, WIN_HEIGHT-30), (WIN_WIDTH, 18))]
        self.moedas      = []
        self.inimigos    = []
        for x, y, larg in layout:
            self.plataformas.append(Plataforma((x, y), (larg, 18)))
            cx = x + larg // 2
            self.moedas.append(Moeda((cx-20, y-20)))
            self.moedas.append(Moeda((cx+20, y-20)))
            vel = random.choice([1.5, 2.0, 2.5]) * (1 + self.num * 0.15)
            self.inimigos.append(Enemy((x+10, y-42), x, larg, vel))
        self.player      = Player((80, WIN_HEIGHT-30))
        self.particulas  = []
        self.moedas_total = len(self.moedas)

    def _draw_bg(self):
        if self.bg:
            self.window.blit(self.bg, (0, 0))
            return
        cores_topo = [(20,60,120),(40,30,80),(15,80,60)]
        cores_base = [(80,160,220),(100,70,140),(60,140,100)]
        idx = (self.num-1) % 3
        ct, cb = cores_topo[idx], cores_base[idx]
        for y in range(WIN_HEIGHT):
            t = y / WIN_HEIGHT
            pygame.draw.line(self.window,
                (int(ct[0]+(cb[0]-ct[0])*t), int(ct[1]+(cb[1]-ct[1])*t), int(ct[2]+(cb[2]-ct[2])*t)),
                (0,y), (WIN_WIDTH,y))
        for x, y, r in self.estrelas:
            pygame.draw.circle(self.window, (255,255,255), (x,y), r)

    def _draw_hud(self):
        # painel esquerdo — vidas e score
        s = pygame.Surface((250, 44), pygame.SRCALPHA)
        pygame.draw.rect(s, (20,20,40,180), (0,0,250,44), border_radius=10)
        self.window.blit(s, (10, 10))
        for i in range(self.player.vidas):
            cx = 35 + i * 32
            pygame.draw.polygon(self.window, C_VERMELHO, [(cx,18),(cx-10,30),(cx,28),(cx+10,30)])
        txt = self.fm.render(f'Score: {self.score:05d}', True, C_BRANCO)
        self.window.blit(txt, txt.get_rect(center=(170, 32)))

        # painel central — nível e moedas
        s2 = pygame.Surface((200, 44), pygame.SRCALPHA)
        pygame.draw.rect(s2, (20,20,40,180), (0,0,200,44), border_radius=10)
        self.window.blit(s2, (WIN_WIDTH//2-100, 10))
        t2 = self.fm.render(f'Nível {self.num}  🪙{self.moedas_total-len(self.moedas)}/{self.moedas_total}', True, C_AMARELO)
        self.window.blit(t2, t2.get_rect(center=(WIN_WIDTH//2, 32)))

        # controles (canto direito)
        s3 = pygame.Surface((200, 100), pygame.SRCALPHA)
        pygame.draw.rect(s3, (20,20,40,170), (0,0,200,100), border_radius=10)
        self.window.blit(s3, (WIN_WIDTH-210, 10))
        for i, linha in enumerate(['← → / A D : Mover','ESPAÇO / W : Pular','Pule nos inimigos!','ESC : Menu']):
            cor = C_AMARELO if i==2 else C_CINZA
            t3 = self.fp.render(linha, True, cor)
            self.window.blit(t3, (WIN_WIDTH-205, 18 + i*22))

    def run(self) -> int:
        """Retorna o score ao sair do nível."""
        self.sons.musica_jogo()
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); raise SystemExit
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.sons.parar()
                    return self.score

            teclas = pygame.key.get_pressed()
            pulou = self.player.handle_input(teclas)
            if pulou: play(self.sons.pulo)
            self.player.update(self.plataformas)

            # moedas
            for m in self.moedas[:]:
                m.update()
                if self.player.rect.colliderect(m.rect):
                    self.moedas.remove(m)
                    self.score += ENTITY_SCORE['Moeda']
                    play(self.sons.moeda)
                    for _ in range(10):
                        self.particulas.append(Particula(m.rect.centerx, m.rect.centery, C_AMARELO))

            # inimigos
            for ini in self.inimigos[:]:
                ini.update(self.plataformas)
                if self.player.rect.colliderect(ini.rect):
                    if self.player.rect.bottom <= ini.rect.centery and self.player.vy > 0:
                        self.inimigos.remove(ini)
                        self.player.vy = -10
                        self.score += ENTITY_SCORE['Enemy']
                        play(self.sons.stomp)
                        for _ in range(16):
                            self.particulas.append(Particula(ini.rect.centerx, ini.rect.centery, C_VERMELHO))
                    else:
                        if self.player.take_damage():
                            play(self.sons.hit)

            # partículas
            for p in self.particulas[:]:
                p.update()
                if p.vida <= 0: self.particulas.remove(p)

            # caiu
            if self.player.rect.top > WIN_HEIGHT + 40:
                self.player.vidas -= 1
                play(self.sons.hit, 0.6)
                self.player.rect.midbottom = (80, WIN_HEIGHT-30)
                self.player.vy = 0

            # game over
            if self.player.vidas <= 0:
                self.sons.parar()
                play(self.sons.gameover)
                return -1   # sinaliza game over

            # passou de nível
            if len(self.moedas) == 0:
                self.score += self.num * ENTITY_SCORE['Level']
                self.sons.parar()
                play(self.sons.levelup)
                return self.score  # score positivo = venceu

            # desenho
            self._draw_bg()
            for p in self.plataformas: p.draw(self.window)
            for m in self.moedas:      m.draw(self.window)
            for ini in self.inimigos:  ini.draw(self.window)
            for p in self.particulas:  p.draw(self.window)
            self.player.draw(self.window)
            self._draw_hud()
            pygame.display.flip()
            clock.tick(FPS)
