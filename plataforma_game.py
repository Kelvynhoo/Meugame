"""
╔══════════════════════════════════════╗
║        PLATAFORMA AVENTURA          ║
║   Jogo criado com Python + Pygame   ║
╚══════════════════════════════════════╝

COMO RODAR:
  1. pip install pygame
  2. python plataforma_game.py

ESTRUTURA DE ASSETS (opcional):
  assets/
    player.png         (36x50 px recomendado)
    enemy.png          (38x42 px recomendado)
    background1.png    (900x550 px)
    background2.png    (900x550 px)
    background3.png    (900x550 px)
    platform.png       (qualquer largura x 18px)
    coin.png           (20x20 px)

Se os arquivos não existirem, o jogo usa gráficos gerados por código.

COMO COMPILAR PARA EXE:
  pip install pyinstaller
  pyinstaller --onefile plataforma_game.py
  Copie a pasta assets/ para dentro da pasta dist/
"""

import pygame
import sys
import random
import math
import os

# ─────────────────────────────────────────
#  CONFIGURAÇÕES GERAIS
# ─────────────────────────────────────────
LARGURA, ALTURA = 900, 550
FPS = 60
GRAVIDADE = 0.6
VELOCIDADE_PULO = -14
VELOCIDADE_PLAYER = 5
PASTA_ASSETS = "assets"

PRETO        = (10,  10,  10)
BRANCO       = (255, 255, 255)
AZUL_CEU     = (30,  120, 200)
VERDE        = (60,  180,  60)
VERDE_ESCURO = (30,  100,  30)
VERMELHO     = (220,  50,  50)
AMARELO      = (255, 210,  30)
LARANJA      = (255, 140,  20)
CINZA        = (160, 160, 160)
ROXO         = ( 90,  40, 150)
COR_PLAT     = ( 80,  50,  20)
COR_PLAT2    = (120,  80,  30)

pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Plataforma Aventura 🎮")
clock = pygame.time.Clock()

fonte_titulo  = pygame.font.SysFont("Arial", 56, bold=True)
fonte_grande  = pygame.font.SysFont("Arial", 36, bold=True)
fonte_media   = pygame.font.SysFont("Arial", 24)
fonte_pequena = pygame.font.SysFont("Arial", 18)


# ─────────────────────────────────────────
#  CARREGADOR DE ASSETS
# ─────────────────────────────────────────
_cache_imagens = {}

def carregar_imagem(nome_arquivo, tamanho=None):
    """
    Tenta carregar assets/nome_arquivo.
    Se não existir, retorna None (o código usa fallback desenhado).
    """
    caminho = os.path.join(PASTA_ASSETS, nome_arquivo)
    if caminho in _cache_imagens:
        return _cache_imagens[caminho]
    if not os.path.exists(caminho):
        return None
    try:
        img = pygame.image.load(caminho).convert_alpha()
        if tamanho:
            img = pygame.transform.scale(img, tamanho)
        _cache_imagens[caminho] = img
        return img
    except Exception:
        return None


def carregar_backgrounds():
    """Carrega backgrounds para até 3 níveis. Retorna lista (None se não existir)."""
    bgs = []
    for i in range(1, 4):
        img = carregar_imagem(f"background{i}.png", (LARGURA, ALTURA))
        bgs.append(img)
    return bgs


# ─────────────────────────────────────────
#  SISTEMA DE SOM
# ─────────────────────────────────────────
_cache_sons = {}

def carregar_som(nome):
    """
    Tenta carregar assets/nome (ex: 'jump.wav').
    Formatos aceitos pelo pygame: .wav, .ogg
    Se não existir, retorna None — jogo continua sem som.
    """
    caminho = os.path.join(PASTA_ASSETS, nome)
    if caminho in _cache_sons:
        return _cache_sons[caminho]
    if not os.path.exists(caminho):
        return None
    try:
        som = pygame.mixer.Sound(caminho)
        _cache_sons[caminho] = som
        return som
    except Exception:
        return None

def tocar(som, volume=1.0):
    """Toca um som se ele existir."""
    if som:
        som.set_volume(volume)
        som.play()

class Sons:
    """
    Coloque os arquivos de som na pasta assets/ com estes nomes:
      jump.wav      → pulo do player
      coin.wav      → coletar moeda
      hit.wav       → player levou dano
      stomp.wav     → pisou no inimigo
      gameover.wav  → game over
      levelup.wav   → passou de nível
      menu.ogg      → música do menu (loop)
      game.ogg      → música do jogo (loop)
    Sites: mixkit.co  |  freesound.org  |  opengameart.org
    """
    def __init__(self):
        self.pulo     = carregar_som("jump.wav")
        self.moeda    = carregar_som("coin.wav")
        self.hit      = carregar_som("hit.wav")
        self.stomp    = carregar_som("stomp.wav")
        self.gameover = carregar_som("gameover.wav")
        self.levelup  = carregar_som("levelup.wav")
        self._musica_menu = os.path.join(PASTA_ASSETS, "menu.ogg")
        self._musica_jogo = os.path.join(PASTA_ASSETS, "game.ogg")

    def tocar_musica(self, arquivo, volume=0.5):
        if os.path.exists(arquivo):
            try:
                pygame.mixer.music.load(arquivo)
                pygame.mixer.music.set_volume(volume)
                pygame.mixer.music.play(-1)
            except Exception:
                pass

    def musica_menu(self):  self.tocar_musica(self._musica_menu)
    def musica_jogo(self):  self.tocar_musica(self._musica_jogo)
    def parar_musica(self): pygame.mixer.music.stop()

sons = Sons()


# ─────────────────────────────────────────
#  UTILITÁRIOS
# ─────────────────────────────────────────
def texto(surf, msg, fonte, cor, x, y, centralizado=True):
    s = fonte.render(msg, True, cor)
    r = s.get_rect(center=(x, y)) if centralizado else s.get_rect(topleft=(x, y))
    surf.blit(s, r)
    return r

def rect_arredondado(surf, cor, rect, raio=10, alpha=None):
    if alpha is not None:
        s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        pygame.draw.rect(s, (*cor, alpha), (0, 0, rect[2], rect[3]), border_radius=raio)
        surf.blit(s, (rect[0], rect[1]))
    else:
        pygame.draw.rect(surf, cor, rect, border_radius=raio)


# ─────────────────────────────────────────
#  PARTÍCULAS
# ─────────────────────────────────────────
class Particula:
    def __init__(self, x, y, cor):
        self.x = x + random.uniform(-8, 8)
        self.y = y + random.uniform(-8, 8)
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-5, -1)
        self.vida = random.randint(20, 40)
        self.vida_max = self.vida
        self.cor = cor
        self.r = random.randint(3, 7)

    def atualizar(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.vida -= 1

    def desenhar(self, surf):
        alpha = int(255 * self.vida / self.vida_max)
        s = pygame.Surface((self.r*2, self.r*2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.cor, alpha), (self.r, self.r), self.r)
        surf.blit(s, (int(self.x - self.r), int(self.y - self.r)))


# ─────────────────────────────────────────
#  PLAYER
# ─────────────────────────────────────────
def _criar_player_fallback(w, h):
    """Surface desenhada por código quando player.png não existe."""
    img = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.rect(img, AZUL_CEU, (6, 18, 24, 28), border_radius=6)
    pygame.draw.circle(img, (255, 200, 140), (18, 13), 13)
    pygame.draw.circle(img, PRETO, (13, 11), 3)
    pygame.draw.circle(img, PRETO, (23, 11), 3)
    pygame.draw.circle(img, BRANCO, (14, 10), 1)
    pygame.draw.circle(img, BRANCO, (24, 10), 1)
    pygame.draw.arc(img, PRETO, (12, 13, 12, 7), math.pi, 2*math.pi, 2)
    pygame.draw.rect(img, (40, 80, 160), (7, 44, 10, 6), border_radius=3)
    pygame.draw.rect(img, (40, 80, 160), (19, 44, 10, 6), border_radius=3)
    return img


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.w, self.h = 36, 50
        img_asset = carregar_imagem("player.png", (self.w, self.h))
        self.image = img_asset if img_asset else _criar_player_fallback(self.w, self.h)
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.vx = 0
        self.vy = 0
        self.no_chao = False
        self.pulo_seguro = 0
        self.pulo_buffer = 0
        self.vidas = 3
        self.invencivel = 0
        self.piscar = 0

    def processar_entrada(self, teclas):
        self.vx = 0
        if teclas[pygame.K_LEFT]  or teclas[pygame.K_a]: self.vx = -VELOCIDADE_PLAYER
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]: self.vx =  VELOCIDADE_PLAYER
        if teclas[pygame.K_SPACE] or teclas[pygame.K_UP] or teclas[pygame.K_w]:
            self.pulo_buffer = 8
        if self.pulo_buffer > 0 and self.pulo_seguro > 0:
            self.vy = VELOCIDADE_PULO
            self.pulo_buffer = 0
            self.pulo_seguro = 0
            tocar(sons.pulo)

    def atualizar(self, plataformas):
        self.vy += GRAVIDADE
        if self.vy > 20: self.vy = 20

        self.rect.x += int(self.vx)
        self.rect.x = max(0, min(LARGURA - self.w, self.rect.x))
        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if self.vx > 0: self.rect.right = p.rect.left
                elif self.vx < 0: self.rect.left = p.rect.right

        self.rect.y += int(self.vy)
        self.no_chao = False
        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if self.vy > 0:
                    self.rect.bottom = p.rect.top
                    self.vy = 0
                    self.no_chao = True
                elif self.vy < 0:
                    self.rect.top = p.rect.bottom
                    self.vy = 0

        if self.no_chao:   self.pulo_seguro = 8
        else:              self.pulo_seguro = max(0, self.pulo_seguro - 1)
        self.pulo_buffer  = max(0, self.pulo_buffer - 1)

        if self.invencivel > 0: self.invencivel -= 1
        self.piscar = (self.piscar + 1) % 10

    def levar_dano(self, particulas):
        if self.invencivel == 0:
            self.vidas -= 1
            self.invencivel = 90
            self.vy = -8
            for _ in range(18):
                particulas.append(Particula(self.rect.centerx, self.rect.centery, VERMELHO))
            return True
        return False

    def desenhar(self, surf):
        if self.invencivel > 0 and self.piscar < 5:
            return
        surf.blit(self.image, self.rect)


# ─────────────────────────────────────────
#  PLATAFORMA
# ─────────────────────────────────────────
class Plataforma(pygame.sprite.Sprite):
    _tile_cache = {}

    def __init__(self, x, y, larg, alt=18):
        super().__init__()
        self.rect = pygame.Rect(x, y, larg, alt)
        # tenta usar platform.png como tile
        self._tile = carregar_imagem("platform.png", (larg, alt))

    def desenhar(self, surf):
        if self._tile:
            surf.blit(self._tile, self.rect)
        else:
            pygame.draw.rect(surf, COR_PLAT,  self.rect, border_radius=5)
            pygame.draw.rect(surf, COR_PLAT2, (self.rect.x, self.rect.y, self.rect.w, 6), border_radius=5)
            pygame.draw.rect(surf, VERDE,     (self.rect.x, self.rect.y, self.rect.w, 4), border_radius=5)


# ─────────────────────────────────────────
#  MOEDA
# ─────────────────────────────────────────
class Moeda(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.rect = pygame.Rect(x - 10, y - 10, 20, 20)
        self.anim = 0
        self._img = carregar_imagem("coin.png", (20, 20))

    def atualizar(self):
        self.anim = (self.anim + 3) % 360

    def desenhar(self, surf):
        if self._img:
            surf.blit(self._img, self.rect)
        else:
            r = int(9 + 2 * math.sin(math.radians(self.anim)))
            cx, cy = self.rect.centerx, self.rect.centery
            pygame.draw.circle(surf, AMARELO, (cx, cy), r)
            pygame.draw.circle(surf, LARANJA, (cx, cy), r, 2)
            texto(surf, "$", fonte_pequena, PRETO, cx, cy)


# ─────────────────────────────────────────
#  INIMIGO
# ─────────────────────────────────────────
def _criar_inimigo_fallback(w, h):
    img = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.ellipse(img, VERMELHO, (2, 16, 34, 26))
    pygame.draw.circle(img, VERMELHO, (19, 13), 14)
    pygame.draw.circle(img, AMARELO, (13, 11), 5)
    pygame.draw.circle(img, AMARELO, (25, 11), 5)
    pygame.draw.circle(img, PRETO,   (14, 12), 3)
    pygame.draw.circle(img, PRETO,   (26, 12), 3)
    pygame.draw.line(img, PRETO, (9, 6),  (17, 9), 3)
    pygame.draw.line(img, PRETO, (21, 9), (29, 6), 3)
    pygame.draw.arc(img, PRETO, (11, 16, 16, 8), 0, math.pi, 2)
    return img


class Inimigo(pygame.sprite.Sprite):
    def __init__(self, x, y, larg_plat, velocidade=2):
        super().__init__()
        self.w, self.h = 38, 42
        self.rect = pygame.Rect(x, y - self.h, self.w, self.h)
        self.vx = velocidade
        self.vy = 0
        self.borda_esq = x
        self.borda_dir = x + larg_plat - self.w
        self.anim = 0
        self.vivo = True
        img_asset = carregar_imagem("enemy.png", (self.w, self.h))
        self._img = img_asset

    def atualizar(self, plataformas):
        self.anim = (self.anim + 4) % 360
        self.vy += GRAVIDADE
        self.rect.y += int(self.vy)
        for p in plataformas:
            if self.rect.colliderect(p.rect) and self.vy > 0:
                self.rect.bottom = p.rect.top
                self.vy = 0
        self.rect.x += self.vx
        if self.rect.left <= self.borda_esq or self.rect.right >= self.borda_dir + self.w:
            self.vx *= -1

    def desenhar(self, surf):
        if self._img:
            # espelha a imagem conforme direção
            img = pygame.transform.flip(self._img, self.vx < 0, False)
            surf.blit(img, self.rect)
        else:
            x, y = self.rect.x, self.rect.y
            pygame.draw.ellipse(surf, VERMELHO, (x+2, y+16, 34, 26))
            pygame.draw.circle(surf, VERMELHO, (x+19, y+13), 14)
            pygame.draw.circle(surf, AMARELO, (x+13, y+11), 5)
            pygame.draw.circle(surf, AMARELO, (x+25, y+11), 5)
            pygame.draw.circle(surf, PRETO,   (x+14, y+12), 3)
            pygame.draw.circle(surf, PRETO,   (x+26, y+12), 3)
            pygame.draw.line(surf, PRETO, (x+9, y+6),  (x+17, y+9), 3)
            pygame.draw.line(surf, PRETO, (x+21, y+9), (x+29, y+6), 3)
            pygame.draw.arc(surf, PRETO, (x+11, y+16, 16, 8), 0, math.pi, 2)
            offset = int(4 * math.sin(math.radians(self.anim)))
            pygame.draw.rect(surf, (180, 30, 30), (x+6,  y+40, 10, 6+offset), border_radius=3)
            pygame.draw.rect(surf, (180, 30, 30), (x+22, y+40, 10, 6-offset), border_radius=3)


# ─────────────────────────────────────────
#  CONSTRUÇÃO DO NÍVEL
# ─────────────────────────────────────────
def criar_nivel(nivel):
    plataformas = [Plataforma(0, ALTURA - 30, LARGURA)]
    moedas = []
    inimigos = []

    if nivel == 1:
        dados = [(100,420,160),(320,360,140),(520,300,160),(720,240,160),(200,250,120),(450,190,120)]
    elif nivel == 2:
        dados = [(80,420,130),(260,360,120),(440,300,130),(640,250,120),(820,200,120),(150,220,110),(380,170,100),(600,130,110)]
    else:
        dados = [(60,430,110),(200,370,100),(360,310,110),(520,260,100),(680,210,110),(840,160,100),(120,200,100),(310,150,100),(530,110,90)]

    for x, y, larg in dados:
        plataformas.append(Plataforma(x, y, larg))
        cx = x + larg // 2
        moedas.append(Moeda(cx - 20, y - 20))
        moedas.append(Moeda(cx + 20, y - 20))
        vel = random.choice([1.5, 2, 2.5]) * (1 + nivel * 0.15)
        inimigos.append(Inimigo(x + 10, y, larg, vel))

    return plataformas, moedas, inimigos


# ─────────────────────────────────────────
#  FUNDO
# ─────────────────────────────────────────
estrelas = [(random.randint(0, LARGURA), random.randint(0, ALTURA//2), random.randint(1,3)) for _ in range(80)]
_backgrounds = None  # carregado na primeira execução

def desenhar_fundo(surf, nivel):
    global _backgrounds
    if _backgrounds is None:
        _backgrounds = carregar_backgrounds()

    idx = (nivel - 1) % 3
    bg = _backgrounds[idx]
    if bg:
        surf.blit(bg, (0, 0))
        return

    # fallback gradiente
    cores_topo = [(20,60,120),(40,30,80),(15,80,60)]
    cores_base = [(80,160,220),(100,70,140),(60,140,100)]
    ct = cores_topo[idx]
    cb = cores_base[idx]
    for y in range(ALTURA):
        t = y / ALTURA
        r = int(ct[0] + (cb[0]-ct[0])*t)
        g = int(ct[1] + (cb[1]-ct[1])*t)
        b = int(ct[2] + (cb[2]-ct[2])*t)
        pygame.draw.line(surf, (r,g,b), (0,y), (LARGURA,y))
    for x, y, r in estrelas:
        pygame.draw.circle(surf, BRANCO, (x,y), r)


# ─────────────────────────────────────────
#  HUD
# ─────────────────────────────────────────
def desenhar_hud(surf, player, score, nivel, moedas_restantes, moedas_total):
    rect_arredondado(surf, (20,20,40), (10, 10, 250, 44), 10, 180)
    for i in range(player.vidas):
        cx = 35 + i * 32
        pygame.draw.polygon(surf, VERMELHO, [(cx,18),(cx-10,30),(cx,28),(cx+10,30)])
    texto(surf, f"Score: {score:05d}", fonte_media, BRANCO, 170, 32)

    rect_arredondado(surf, (20,20,40), (LARGURA//2-90, 10, 180, 44), 10, 180)
    texto(surf, f"Nível {nivel}  🪙{moedas_total - moedas_restantes}/{moedas_total}", fonte_media, AMARELO, LARGURA//2, 32)

    rect_arredondado(surf, (20,20,40), (LARGURA-210, 10, 200, 100), 10, 170)
    texto(surf, "← → / A D : Mover",  fonte_pequena, CINZA, LARGURA-110, 28, False)
    texto(surf, "ESPAÇO / W : Pular",  fonte_pequena, CINZA, LARGURA-110, 48, False)
    texto(surf, "Pule nos inimigos!",   fonte_pequena, AMARELO, LARGURA-110, 68, False)
    texto(surf, "ESC : Menu",           fonte_pequena, CINZA, LARGURA-110, 88, False)


# ─────────────────────────────────────────
#  TELA DE MENU
# ─────────────────────────────────────────
def tela_menu(melhor_score):
    t = 0
    sons.musica_menu()
    while True:
        t += 1
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN: return
                if event.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()

        for y in range(ALTURA):
            r = int(10 + 20*math.sin(math.radians(t + y//3)))
            pygame.draw.line(tela, (r, r+20, 80+r), (0,y), (LARGURA,y))

        pulse = int(3 * math.sin(math.radians(t*3)))
        rect_arredondado(tela, ROXO, (LARGURA//2-230, 95+pulse, 460, 85), 18, 210)
        texto(tela, "PLATAFORMA AVENTURA", fonte_titulo, AMARELO, LARGURA//2, 140+pulse)

        brilho = 200 + int(55*math.sin(math.radians(t*4)))
        rect_arredondado(tela, VERDE_ESCURO, (LARGURA//2-150, 225, 300, 60), 14)
        texto(tela, "▶  JOGAR  [ENTER]", fonte_grande, (brilho, 255, brilho), LARGURA//2, 255)

        # ── CONTROLES NO MENU (requisito do trabalho) ──
        rect_arredondado(tela, (20,20,40), (LARGURA//2-220, 305, 440, 175), 12, 210)
        texto(tela, "🎮  CONTROLES", fonte_media, AMARELO, LARGURA//2, 328)
        controles = [
            ("← / →  ou  A / D", "Mover o personagem"),
            ("ESPAÇO / W / ↑",   "Pular (segure para pular mais alto)"),
            ("Pular em cima",     "Eliminar inimigo"),
            ("Coletar moedas",    "Avança para o próximo nível"),
            ("ESC",               "Pausar / Voltar ao menu"),
        ]
        for i, (tecla, acao) in enumerate(controles):
            y_linha = 355 + i * 23
            texto(tela, f"{tecla}  →  {acao}", fonte_pequena, CINZA, LARGURA//2, y_linha)

        texto(tela, f"Melhor pontuação: {melhor_score:05d}", fonte_media, AMARELO, LARGURA//2, 500)
        texto(tela, "ESC para sair", fonte_pequena, CINZA, LARGURA//2, 530)

        pygame.display.flip()
        clock.tick(FPS)


# ─────────────────────────────────────────
#  TELA GAME OVER
# ─────────────────────────────────────────
def tela_game_over(score, melhor_score):
    for _ in range(180):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
        rect_arredondado(tela, (10,10,10), (0,0,LARGURA,ALTURA), 0, 190)
        texto(tela, "GAME OVER", fonte_titulo, VERMELHO, LARGURA//2, 200)
        texto(tela, f"Pontuação: {score:05d}", fonte_grande, BRANCO, LARGURA//2, 280)
        texto(tela, f"Melhor:    {melhor_score:05d}", fonte_grande, AMARELO, LARGURA//2, 330)
        texto(tela, "ENTER → Jogar de novo   |   ESC → Menu", fonte_media, CINZA, LARGURA//2, 420)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_RETURN]: return "jogar"
        if teclas[pygame.K_ESCAPE]: return "menu"
        pygame.display.flip()
        clock.tick(FPS)
    return "menu"


# ─────────────────────────────────────────
#  TELA PRÓXIMO NÍVEL
# ─────────────────────────────────────────
def tela_proximo_nivel(nivel, score):
    for frame in range(100):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
        rect_arredondado(tela, (10,30,10), (0,0,LARGURA,ALTURA), 0, 220)
        texto(tela, f"NÍVEL {nivel-1} COMPLETO!", fonte_titulo, VERDE, LARGURA//2, 220)
        texto(tela, f"Pontuação: {score}", fonte_grande, AMARELO, LARGURA//2, 300)
        texto(tela, f"Preparando Nível {nivel}...", fonte_media, CINZA, LARGURA//2, 360)
        barra = int(LARGURA * 0.6 * frame / 100)
        pygame.draw.rect(tela, CINZA, (LARGURA//2-270, 410, int(LARGURA*0.6), 20), border_radius=10)
        pygame.draw.rect(tela, VERDE, (LARGURA//2-270, 410, barra, 20), border_radius=10)
        pygame.display.flip()
        clock.tick(FPS)


# ─────────────────────────────────────────
#  LOOP PRINCIPAL DO JOGO
# ─────────────────────────────────────────
def jogar():
    nivel = 1
    score = 0
    sons.parar_musica()
    sons.musica_jogo()
    plataformas, moedas, inimigos = criar_nivel(nivel)
    moedas_total = len(moedas)
    player = Player(80, ALTURA - 30)
    particulas = []

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return score

        teclas = pygame.key.get_pressed()
        player.processar_entrada(teclas)
        player.atualizar(plataformas)

        for m in moedas[:]:
            m.atualizar()
            if player.rect.colliderect(m.rect):
                moedas.remove(m)
                score += 10
                tocar(sons.moeda)
                for _ in range(10):
                    particulas.append(Particula(m.rect.centerx, m.rect.centery, AMARELO))

        for ini in inimigos[:]:
            ini.atualizar(plataformas)
            if player.rect.colliderect(ini.rect):
                if player.rect.bottom <= ini.rect.centery and player.vy > 0:
                    inimigos.remove(ini)
                    player.vy = VELOCIDADE_PULO * 0.7
                    score += 50
                    tocar(sons.stomp)
                    for _ in range(16):
                        particulas.append(Particula(ini.rect.centerx, ini.rect.centery, VERMELHO))
                else:
                    if player.levar_dano(particulas):
                        tocar(sons.hit)

        for p in particulas[:]:
            p.atualizar()
            if p.vida <= 0: particulas.remove(p)

        if player.rect.top > ALTURA + 40:
            player.vidas -= 1
            tocar(sons.hit, 0.6)
            player.rect.midbottom = (80, ALTURA - 30)
            player.vy = 0

        if player.vidas <= 0:
            sons.parar_musica()
            tocar(sons.gameover)
            return score

        if len(moedas) == 0:
            score += nivel * 200
            nivel += 1
            sons.parar_musica()
            tocar(sons.levelup)
            tela_proximo_nivel(nivel, score)
            sons.musica_jogo()
            plataformas, moedas, inimigos = criar_nivel(nivel)
            moedas_total = len(moedas)
            player.rect.midbottom = (80, ALTURA - 30)
            player.vidas = min(player.vidas + 1, 5)
            player.vy = 0

        # ── DESENHO ──
        desenhar_fundo(tela, nivel)
        for p in plataformas: p.desenhar(tela)
        for m in moedas:      m.desenhar(tela)
        for ini in inimigos:  ini.desenhar(tela)
        for p in particulas:  p.desenhar(tela)
        player.desenhar(tela)
        desenhar_hud(tela, player, score, nivel, len(moedas), moedas_total)

        pygame.display.flip()
        clock.tick(FPS)


# ─────────────────────────────────────────
#  PONTO DE ENTRADA
# ─────────────────────────────────────────
def main():
    melhor_score = 0
    while True:
        tela_menu(melhor_score)
        score = jogar()
        melhor_score = max(melhor_score, score)
        resultado = tela_game_over(score, melhor_score)
        if resultado == "jogar":
            score = jogar()
            melhor_score = max(melhor_score, score)

if __name__ == "__main__":
    main()
