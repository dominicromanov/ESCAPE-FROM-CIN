from pathlib import Path
import pygame
from constants import SOUNDS_PATH, MUSIC_PATH

RAIZ = Path(__file__).resolve().parent.parent
_cache = {}   # cada som é carregado do disco uma vez só


def tocar_som(nome, volume=0.6):
    """Toca um efeito sonoro de assets/sounds. Se der erro, o jogo segue sem o som."""
    try:
        if nome not in _cache:
            _cache[nome] = pygame.mixer.Sound(str(RAIZ / SOUNDS_PATH / nome))
        _cache[nome].set_volume(volume)
        _cache[nome].play()
    except (pygame.error, FileNotFoundError) as erro:
        print(f"[audio] não toquei {nome}: {erro}")


def tocar_musica(nome, volume=0.4):
    """Toca uma música de assets/music em loop."""
    try:
        pygame.mixer.music.load(str(RAIZ / MUSIC_PATH / nome))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)    # -1 = repete para sempre
    except (pygame.error, FileNotFoundError) as erro:
        print(f"[audio] não toquei {nome}: {erro}")