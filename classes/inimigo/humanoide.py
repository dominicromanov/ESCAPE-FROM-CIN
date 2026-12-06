from constants import FPS
from .inimigo import Inimigo


class Humanoide(Inimigo):
    """Inimigo terrestre: anda, para, espera e ataca."""
    PASTA = "humanoide"
    TOTAL_FRAMES = {"WALK": 4, "ATTACK": 3, "FALL": 1}

    ALTURA_ALVO = 140           # parecido com o player (hitbox dele é 140)
    VIDA_MAXIMA = 50            # 3 socos do player (dano 25)
    DANO = 1
    DISTANCIA_DETECCAO = 110    # a que distância "enxerga" o player
    ALCANCE_ATAQUE = 20         # o braço/arma alcança mais que o robô
    FRAMES_ATIVOS_ATAQUE = (1, 2)  # ajuste conforme a arte (índices contam de 0)

    VELOCIDADE_EXTRA = 2        # px/frame a mais que o cenário
    ESPERA_ATAQUE = FPS // 2    # espera antes de atacar, em frames (30 = 0,5 s)
    RECARGA = FPS               # pausa depois de atacar, em frames (60 = 1 s)
    SOM_ATAQUE = "ataque_humanoide.wav"