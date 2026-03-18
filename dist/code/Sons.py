# ─── Sons.py ────────────────────────────────────────────
# Sistema de som. Coloque na pasta assets/:
#   jump.wav, coin.wav, hit.wav, stomp.wav,
#   gameover.wav, levelup.wav, menu.ogg, game.ogg
import os
import pygame
from code.Const import ASSET_DIR

_cache = {}

def _load(nome):
    path = os.path.join(ASSET_DIR, nome)
    if path in _cache: return _cache[path]
    if not os.path.exists(path): return None
    try:
        s = pygame.mixer.Sound(path)
        _cache[path] = s
        return s
    except Exception:
        return None

def play(som, volume=1.0):
    if som:
        som.set_volume(volume)
        som.play()

class Sons:
    def __init__(self):
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        self.pulo     = _load('jump.wav')
        self.moeda    = _load('coin.wav')
        self.hit      = _load('hit.wav')
        self.stomp    = _load('stomp.wav')
        self.gameover = _load('gameover.wav')
        self.levelup  = _load('levelup.wav')
        self._menu    = os.path.join(ASSET_DIR, 'menu.wav')
        self._game    = os.path.join(ASSET_DIR, 'game.wav')
        self.select = _load('select.wav')

    def _play_music(self, path, vol=0.5):
        if os.path.exists(path):
            try:
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(vol)
                pygame.mixer.music.play(-1)
            except Exception: pass

    def musica_menu(self): self._play_music(self._menu)
    def musica_jogo(self): self._play_music(self._game)
    def parar(self):       pygame.mixer.music.stop()
