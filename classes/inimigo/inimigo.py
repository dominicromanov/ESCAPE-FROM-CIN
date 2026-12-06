from pathlib import Path
import pygame
from utils.audio import tocar_som

from classes.game_object import GameObject
from constants import LARGURA, CHAO_Y, FPS


class Inimigo(GameObject):
    """Base de todos os inimigos. Cada inimigo só sobrescreve as configurações."""

    # --- configurações (a subclasse sobrescreve) ---
    PASTA = None
    TOTAL_FRAMES = {"WALK": 4, "ATTACK": 4, "FALL": 2}
    ALTURA_ALVO = 60
    VIDA_MAXIMA = 50
    DANO = 1
    DISTANCIA_DETECCAO = 40
    ALCANCE_ATAQUE = 30
    FRAMES_ATIVOS_ATAQUE = (2, 3)
    VELOCIDADE_EXTRA = 1            # px/frame a mais que o cenário (0 = "casado" com o fundo)
    ESPERA_ATAQUE = FPS // 2        # 0,5 s antes de atacar
    RECARGA = FPS                   # 1 s sem atacar depois de um ataque
    INTERVALO = {"WALK": 8, "ATTACK": 8, "FALL": 12}  # frames do jogo por frame de animação
    VIRAR_SPRITES = False           # True se a arte original olhar para a DIREITA

    ESQUERDA = -1
    DIREITA = 1
    SOM_ATAQUE = None
    SOM_MORTE = "morte_inimigo.wav"

    ANIMACAO_DO_ESTADO = {
        "ANDANDO": "WALK",
        "PREPARANDO": "WALK",
        "ATACANDO": "ATTACK",
        "MORRENDO": "FALL",
    }

    _cache = {}          # sprites virados para a ESQUERDA (carregados 1 vez só)
    _cache_direita = {}  # as mesmas animações espelhadas, para quem anda para a DIREITA

    # ---------- carregamento ----------
    @classmethod
    def _carregar_animacoes(cls):
        if cls.PASTA in Inimigo._cache:
            return Inimigo._cache[cls.PASTA]

        raiz = Path(__file__).resolve().parent.parent.parent
        pasta = raiz / "assets" / "inimigos" / cls.PASTA

        recortados = {}
        for estado, total in cls.TOTAL_FRAMES.items():
            lista = []
            for i in range(1, total + 1):
                img = pygame.image.load(str(pasta / estado / f"{estado}_{i:02d}.png")).convert_alpha()
                img = img.subsurface(img.get_bounding_rect(min_alpha=100)).copy()  # tira margem transparente
                lista.append(img)
            recortados[estado] = lista

        # mesma escala para todos os frames (senão o robô "encolhe" ao atacar)
        escala = cls.ALTURA_ALVO / recortados["WALK"][0].get_height()
        animacoes = {}
        for estado, lista in recortados.items():
            animacoes[estado] = []
            for img in lista:
                tamanho = (max(1, round(img.get_width() * escala)),
                           max(1, round(img.get_height() * escala)))
                img = pygame.transform.scale(img, tamanho)
                if cls.VIRAR_SPRITES:
                    img = pygame.transform.flip(img, True, False)
                animacoes[estado].append(img)

        Inimigo._cache[cls.PASTA] = animacoes
        return animacoes

    @classmethod
    def _obter_animacoes(cls, direcao):
        """Animações para a direção pedida. A versão da direita é o espelho da esquerda."""
        esquerda = cls._carregar_animacoes()
        if direcao == Inimigo.ESQUERDA:
            return esquerda

        if cls.PASTA not in Inimigo._cache_direita:
            Inimigo._cache_direita[cls.PASTA] = {
                estado: [pygame.transform.flip(frame, True, False) for frame in frames]
                for estado, frames in esquerda.items()
            }
        return Inimigo._cache_direita[cls.PASTA]

    # ---------- criação ----------
    def __init__(self, velocidade_extra=None, direcao=-1):
        """direcao: -1 = anda para a esquerda (nasce à direita); 1 = anda para a direita (nasce à esquerda)."""
        self.direcao = Inimigo.DIREITA if direcao == Inimigo.DIREITA else Inimigo.ESQUERDA
        self.animacoes = self._obter_animacoes(self.direcao)
        super().__init__(self.animacoes["WALK"][0])  # rect = tamanho total do inimigo

        if self.direcao == Inimigo.ESQUERDA:
            self.rect.left = LARGURA      # nasce fora da tela, à direita
        else:
            self.rect.right = 0           # nasce fora da tela, à esquerda
        self.rect.bottom = CHAO_Y
        self.velocidade_extra = self.VELOCIDADE_EXTRA if velocidade_extra is None else velocidade_extra

        self.vida = self.VIDA_MAXIMA
        self.estado = "ANDANDO"
        self.indice_frame = 0
        self.contador_anim = 0
        self.contador_estado = 0
        self.recarga = 0
        self.ja_acertou = False
        self.removivel = False

    # ---------- propriedades ----------
    @property
    def esta_vivo(self):
        return self.vida > 0

    # ---------- lógica principal ----------
    def atualizar(self, velocidade_mundo, alvo=None):
        """alvo = pygame.Rect do player (ou None)."""
        if self.estado == "ANDANDO":
            # esquerda: -(mundo + extra) | direita: +(mundo + extra)  -> mesma velocidade na tela
            self.rect.x += self.direcao * (velocidade_mundo + self.velocidade_extra)
            if self.recarga > 0:
                self.recarga -= 1
            elif alvo is not None and self._viu(alvo):
                self._mudar_estado("PREPARANDO")
        else:
            # parado: só acompanha o cenário (que sempre anda para a esquerda)
            self.rect.x -= velocidade_mundo
            if self.estado == "PREPARANDO":
                self.contador_estado += 1
                if self.contador_estado >= self.ESPERA_ATAQUE:
                    self._mudar_estado("ATACANDO")

        self._avancar_animacao()

    def _zona_frente(self):
        """Área na frente do inimigo (na direção em que ele anda) onde ele enxerga o player."""
        if self.direcao == Inimigo.ESQUERDA:
            return pygame.Rect(self.rect.left - self.DISTANCIA_DETECCAO, self.rect.top,
                               self.rect.width + self.DISTANCIA_DETECCAO, self.rect.height)
        return pygame.Rect(self.rect.left, self.rect.top,
                           self.rect.width + self.DISTANCIA_DETECCAO, self.rect.height)

    def _viu(self, alvo):
        return self._zona_frente().colliderect(alvo)

    def _mudar_estado(self, novo):
        self.estado = novo
        self.indice_frame = 0
        self.contador_anim = 0
        self.contador_estado = 0
        if novo == "ATACANDO":
            self.ja_acertou = False
        if self.SOM_ATAQUE:
            tocar_som(self.SOM_ATAQUE)
        elif novo == "MORRENDO":
            tocar_som(self.SOM_MORTE)

    def _avancar_animacao(self):
        nome = self.ANIMACAO_DO_ESTADO[self.estado]
        total = len(self.animacoes[nome])

        if self.estado != "PREPARANDO":  # na espera fica congelado no 1º frame
            self.contador_anim += 1
            if self.contador_anim >= self.INTERVALO[nome]:
                self.contador_anim = 0
                if self.indice_frame < total - 1:
                    self.indice_frame += 1
                elif self.estado == "ANDANDO":
                    self.indice_frame = 0
                elif self.estado == "ATACANDO":
                    self._mudar_estado("ANDANDO")
                    self.recarga = self.RECARGA
                elif self.estado == "MORRENDO":
                    self.removivel = True

        nome = self.ANIMACAO_DO_ESTADO[self.estado]  # o estado pode ter mudado
        frames = self.animacoes[nome]
        self.imagem = frames[min(self.indice_frame, len(frames) - 1)]

    # ---------- combate ----------
    def obter_dados_ataque(self):
        ativo = (
            self.estado == "ATACANDO"
            and self.indice_frame in self.FRAMES_ATIVOS_ATAQUE
            and not self.ja_acertou
        )
        hitbox = None
        if ativo:
            # o golpe sai pela frente: esquerda = antes do rect, direita = depois do rect
            if self.direcao == Inimigo.ESQUERDA:
                x = self.rect.left - self.ALCANCE_ATAQUE
            else:
                x = self.rect.left
            hitbox = pygame.Rect(
                x, self.rect.top,
                self.rect.width + self.ALCANCE_ATAQUE, self.rect.height,
            )
        return {"ativo": ativo, "hitbox": hitbox, "dano": self.DANO}

    def registrar_acerto(self):
        """Chame quando o ataque acertou o player (evita dano repetido no mesmo golpe)."""
        self.ja_acertou = True

    def receber_dano(self, quantidade=25):
        if not self.esta_vivo:
            return True
        self.vida = max(0, self.vida - quantidade)
        if not self.esta_vivo:
            self._mudar_estado("MORRENDO")
        return not self.esta_vivo

    # ---------- remoção ----------
    def saiu_da_tela(self):
        if self.direcao == Inimigo.ESQUERDA:
            return self.rect.right < 0
        # direita: saiu pela borda direita (ou ficou muito para trás do cenário)
        return self.rect.left > LARGURA or self.rect.right < -300

    def deve_remover(self):
        return self.saiu_da_tela() or self.removivel

    # ---------- desenho ----------
    def desenhar(self, tela, depuracao=False):
        x = self.rect.centerx - self.imagem.get_width() // 2
        y = self.rect.bottom - self.imagem.get_height()
        tela.blit(self.imagem, (x, y))
        self._desenhar_barra_vida(tela, y)

        if depuracao:
            pygame.draw.rect(tela, (0, 255, 0), self.rect, 2)
            dados = self.obter_dados_ataque()
            if dados["hitbox"] is not None:
                pygame.draw.rect(tela, (255, 50, 50), dados["hitbox"], 2)

    def _desenhar_barra_vida(self, tela, topo_sprite):
        if not self.esta_vivo or self.vida == self.VIDA_MAXIMA:
            return  # só aparece depois de apanhar
        largura = self.rect.width
        barra = pygame.Rect(self.rect.left, topo_sprite - 10, largura, 5)
        pygame.draw.rect(tela, (60, 20, 20), barra)
        preenchido = barra.copy()
        preenchido.width = int(largura * self.vida / self.VIDA_MAXIMA)
        pygame.draw.rect(tela, (220, 50, 50), preenchido)