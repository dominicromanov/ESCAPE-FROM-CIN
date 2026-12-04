from pathlib import Path
import pygame


class PlayerAnimation:
    """Carrega sprites e controla os estados e frames do personagem."""





    # ==================== CONFIGURACAO INICIAL ====================

    # Carrega as imagens e prepara a animação inicial (parado).
    def __init__(self):
        self.animacoes = self._carregar_todas_animacoes()
        self.estado_animacao = "STOP"
        # Número da imagem atual dentro da animação; começa pela primeira.
        self.indice_frame = 0
        # Troca de imagem a cada 120 ms nas animações comuns.
        self.intervalo_animacao_ms = 120
        # O ataque troca de imagem mais rápido, a cada 45 ms.
        self.intervalo_animacao_ataque_ms = 45
        self.ultimo_tempo_animacao = pygame.time.get_ticks()
        # Indica se a sequência visual do golpe ainda está acontecendo.
        self.animando_ataque = False





    # ==================== CARREGAMENTO DAS IMAGENS ====================

    # Busca os arquivos PNG na pasta de imagens do Player.
    def _carregar_todas_animacoes(self):
        # Encontra a pasta a partir deste arquivo, mesmo se o jogo for iniciado de outro lugar.
        pasta = Path(__file__).resolve().parent.parent.parent / "assets" / "player"
        # Confere se a janela do Pygame já foi criada.
        display_ativo = pygame.display.get_surface() is not None

        # Abre uma imagem do disco.
        def carregar(caminho):
            img = pygame.image.load(str(caminho))
            # Com a janela pronta, prepara a imagem para desenhar mais rápido e mantém a transparência.
            return img.convert_alpha() if display_ativo else img

        # Carrega os PNGs numerados em sequência, do 01 até o total.
        def lista(subpasta, prefixo, total):
            return [carregar(pasta / subpasta / f"{prefixo}{i:02d}.png")
                    for i in range(1, total + 1)]

        stop = lista("STOP", "sprite_1_01_", 3)
        # Usa a altura do personagem parado como referência para os ataques.
        altura = stop[0].get_height()
        ataque = []
        # Recorta margens transparentes e normaliza a altura do ataque.
        for img in lista("ATTACK", "attack_", 8):
            # Encontra a região da imagem que não é transparente.
            bbox = img.get_bounding_rect()
            if bbox.width > 0 and bbox.height > 0:
                # Recorta as bordas vazias e guarda uma cópia do recorte.
                img = img.subsurface(bbox).copy()
                # Calcula a nova largura sem deformar o desenho.
                largura = max(1, round(bbox.width * (altura / bbox.height)))
                # Redimensiona o ataque para combinar com a altura do Player.
                img = pygame.transform.smoothscale(img, (largura, altura))
            ataque.append(img)
        crouch = carregar(pasta / "CROUCH" / "sprite_2_03_03.png")
        # Organiza as 28 imagens em seis grupos: parado, corrida, pulo, agachado, ataque e morte.
        return {
            "STOP": stop,
            "RUN": lista("RUN", "sprite_2_01_", 7),
            "JUMP": lista("JUMP", "sprite_1_03_", 4),
            "CROUCH": [crouch],
            "ATTACK": ataque,
            "DEAD": lista("FALL", "sprite_2_06_", 5),
        }





    # ==================== ANIMACAO DE ATAQUE ====================

    # Começa a animação do golpe pela primeira imagem.
    def iniciar_ataque(self, tempo_atual):
        self.animando_ataque = True
        self.estado_animacao = "ATTACK"
        self.indice_frame = 0
        self.ultimo_tempo_animacao = tempo_atual



    # Interrompe a sequência visual do ataque.
    def cancelar_ataque(self):
        self.animando_ataque = False





    # ==================== ESCOLHA DA ANIMACAO ====================

    # Escolhe a animação por prioridade: morte, ataque, ar, agachado, andando ou parado.
    def atualizar_estado_animacao(self, esta_vivo, no_chao, agachado, estado_movimento):
        if not esta_vivo:
            estado = "DEAD"
        elif self.animando_ataque:
            estado = "ATTACK"
        elif not no_chao:
            estado = "JUMP"
        elif agachado:
            estado = "CROUCH"
        elif estado_movimento == "ANDANDO":
            estado = "RUN"
        else:
            estado = "STOP"

        # Quando muda de animação, volta à primeira imagem e reinicia a contagem do tempo.
        if estado != self.estado_animacao:
            self.estado_animacao = estado
            self.indice_frame = 0
            self.ultimo_tempo_animacao = pygame.time.get_ticks()





    # ==================== TROCA DE QUADROS ====================

    # Confere se já é hora de mostrar a próxima imagem.
    def atualizar_animacao(self, esta_vivo, no_chao, agachado, estado_movimento):
        agora = pygame.time.get_ticks()
        estado = self.estado_animacao
        intervalo = (self.intervalo_animacao_ataque_ms if estado == "ATTACK"
                     else self.intervalo_animacao_ms)
        # Se ainda não chegou a hora da troca, mantém a imagem atual.
        # O ataque acompanha o tempo real, mesmo se o jogo perder um quadro.
        if estado == "ATTACK":
            avancos = (agora - self.ultimo_tempo_animacao) // intervalo
            if avancos <= 0:
                return
            self.indice_frame += avancos
            self.ultimo_tempo_animacao += avancos * intervalo
            if self.indice_frame >= len(self.animacoes[estado]):
                self.animando_ataque = False
                self.atualizar_estado_animacao(esta_vivo, no_chao, agachado, estado_movimento)
            return
        if agora - self.ultimo_tempo_animacao < intervalo:
            return
        total = len(self.animacoes[estado])
        # Na morte, avança até a última imagem e fica nela.
        if estado == "DEAD":
            if self.indice_frame < total - 1:
                self.indice_frame += 1
        else:
            # O resto da divisão (%) faz voltar ao primeiro quadro após o último.
            self.indice_frame = (self.indice_frame + 1) % total
        self.ultimo_tempo_animacao = agora





    # ==================== IMAGEM E DIRECAO ====================

    # Devolve a imagem do quadro atual para o Player desenhar.
    def obter_imagem_atual(self, olhando_para_esquerda):
        frames = self.animacoes[self.estado_animacao]
        frame = frames[self.indice_frame % len(frames)]
        # Espelha a imagem na horizontal se estiver olhando à esquerda; não vira de cabeça para baixo.
        return pygame.transform.flip(frame, True, False) if olhando_para_esquerda else frame
