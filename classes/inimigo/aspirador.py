from constants import FPS
from .inimigo import Inimigo


class Aspirador(Inimigo):
    """Inimigo 1 (o mais fácil): anda, para, espera e ataca."""
    PASTA = "aspirador"
    TOTAL_FRAMES = {"WALK": 4, "ATTACK": 4, "FALL": 2}

    ALTURA_ALVO = 60            # altura do robô na tela, em pixels
    VIDA_MAXIMA = 25            # 2 socos do player (dano 25)
    DANO = 1                    # vidas que tira do player
    DISTANCIA_DETECCAO = 30     # a que distância "enxerga" o player
    ALCANCE_ATAQUE = 15         # quanto o ataque passa da frente do robô
    FRAMES_ATIVOS_ATAQUE = (2, 3)  # frames do ataque que machucam (o arco branco)

    VELOCIDADE_EXTRA = 1        # px/frame a mais que o cenário (0 = parado em relação ao chão)
    ESPERA_ATAQUE = FPS // 2    # espera antes de atacar, em frames (30 = 0,5 s)
    RECARGA = FPS      
    SOM_ATAQUE = "ataque_aspirador.wav"         # pausa depois de atacar, em frames (60 = 1 s)