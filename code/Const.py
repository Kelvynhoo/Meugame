# ─── Const.py ───────────────────────────────────────────
import pygame

# Janela
WIN_WIDTH = 920
WIN_HEIGHT = 550
FPS = 60

# Física
GRAVIDADE = 0.6
VELOCIDADE_PULO = -14

# Cores
C_PRETO = (10, 10, 10)
C_BRANCO = (255, 255, 255)
C_AZUL = (30, 120, 200)
C_VERDE = (60, 180, 60)
C_VERDE_ESCURO = (30, 100, 30)
C_VERMELHO = (220, 50, 50)
C_AMARELO = (255, 210, 30)
C_LARANJA = (255, 140, 20)
C_CINZA = (160, 160, 160)
C_ROXO = (90, 40, 150)
C_MARROM = (80, 50, 20)
C_MARROM2 = (120, 80, 30)

# Velocidades
ENTITY_SPEED = {'Player': 5, 'Enemy': 2}

# Vida
ENTITY_HEALTH = {'Player': 3, 'Enemy': 1}

# Pontuação
ENTITY_SCORE = {'Enemy': 50, 'Moeda': 10, 'Level': 200}

# Assets
ASSET_DIR = 'assets'

# Controles (editáveis pelo jogador no menu)
CONTROLS = {
    'Mover Esquerda': pygame.K_LEFT,
    'Mover Direita': pygame.K_RIGHT,
    'Pular': pygame.K_SPACE,
    'Mover Esq. (2)': pygame.K_a,
    'Mover Dir. (2)': pygame.K_d,
    'Pular (2)': pygame.K_w,
}


# Atalhos para uso no Player.py
def get_controls():
    return CONTROLS


# Menu
MENU_OPTION = ('JOGAR', 'RANKING', 'CONTROLES', 'SAIR')

# Atalhos diretos para o Player.py
PLAYER_KEY_LEFT = CONTROLS['Mover Esquerda']
PLAYER_KEY_RIGHT = CONTROLS['Mover Direita']
PLAYER_KEY_JUMP = CONTROLS['Pular']
PLAYER_KEY_LEFT2 = CONTROLS['Mover Esq. (2)']
PLAYER_KEY_RIGHT2 = CONTROLS['Mover Dir. (2)']
PLAYER_KEY_JUMP2 = CONTROLS['Pular (2)']
