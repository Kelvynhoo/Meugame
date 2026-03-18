# ─── Const.py ───────────────────────────────────────────
# Todas as constantes do jogo centralizadas aqui.
# Para mudar velocidade, vida, score etc, edite este arquivo.

import pygame

# Janela
WIN_WIDTH  = 900
WIN_HEIGHT = 550
FPS        = 60

# Física
GRAVIDADE       = 0.6
VELOCIDADE_PULO = -14

# Cores
C_PRETO        = (10,  10,  10)
C_BRANCO       = (255, 255, 255)
C_AZUL         = (30,  120, 200)
C_VERDE        = (60,  180,  60)
C_VERDE_ESCURO = (30,  100,  30)
C_VERMELHO     = (220,  50,  50)
C_AMARELO      = (255, 210,  30)
C_LARANJA      = (255, 140,  20)
C_CINZA        = (160, 160, 160)
C_ROXO         = ( 90,  40, 150)
C_MARROM       = ( 80,  50,  20)
C_MARROM2      = (120,  80,  30)

# Velocidades de cada entidade
ENTITY_SPEED = {
    'Player': 5,
    'Enemy':  2,
}

# Vida de cada entidade
ENTITY_HEALTH = {
    'Player': 3,   # número de vidas
    'Enemy':  1,
}

# Pontuação ao eliminar
ENTITY_SCORE = {
    'Enemy':  50,
    'Moeda':  10,
    'Level':  200,  # bônus por completar nível
}

# Caminhos de assets
ASSET_DIR = 'assets'

# Controles Player
PLAYER_KEY_LEFT  = pygame.K_LEFT
PLAYER_KEY_RIGHT = pygame.K_RIGHT
PLAYER_KEY_JUMP  = pygame.K_SPACE
PLAYER_KEY_LEFT2  = pygame.K_a
PLAYER_KEY_RIGHT2 = pygame.K_d
PLAYER_KEY_JUMP2  = pygame.K_w

# Menu
MENU_OPTION = ('JOGAR', 'SAIR')
