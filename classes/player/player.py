import math
import pygame
from utils.audio import tocar_som

from classes.game_object import GameObject
from constants import LARGURA, ALTURA, FPS, CHAO_Y
from .player_animation import PlayerAnimation


# Permite usar os dados da animação diretamente pelo Player, sem copiar os valores.
def _atributo_animacao(nome):
    # Uma função lê o valor e a outra permite alterá-lo.
    return property(
        lambda self: getattr(self.animacao, nome),
        lambda self, valor: setattr(self.animacao, nome, valor),
    )


class Player(GameObject):
    """Personagem: movimento, colisões, combate e animação."""

    # Atalhos para os dados das animações, como o estado e a imagem atual.
    animacoes = _atributo_animacao("animacoes")
    estado_animacao = _atributo_animacao("estado_animacao")
    indice_frame = _atributo_animacao("indice_frame")
    intervalo_animacao_ms = _atributo_animacao("intervalo_animacao_ms")
    intervalo_animacao_ataque_ms = _atributo_animacao("intervalo_animacao_ataque_ms")
    ultimo_tempo_animacao = _atributo_animacao("ultimo_tempo_animacao")
    animando_ataque = _atributo_animacao("animando_ataque")





    # ==================== CONFIGURACAO INICIAL ====================

    # Configura tudo que o personagem precisa quando nasce.
    def __init__(self, x=100, y=None):
        self.animacao = PlayerAnimation()

    
        # Chama a classe GameObject da equipe usando a primeira imagem do Player parado.
        super().__init__(self.animacoes["STOP"][0])

        # Física: coordenadas decimais e hitbox inteira.
        # Tamanho da caixa de colisão do corpo, em pixels, não da imagem.
        self.largura = 60
        self.altura_normal = 140
        # Quando agacha, a caixa fica menor.
        self.altura_agachado = 96
        self.altura = self.altura_normal
        # Guarda posições com casas decimais para o movimento não perder precisão.
        self.x = float(x)
        # Se não receber uma posição Y, nasce com os pés no chão.
        self.y = float(CHAO_Y - self.altura) if y is None else float(y)
        # Cria o retângulo que o Pygame usa para detectar colisões (X, Y, largura, altura).
        self.rect = pygame.Rect(round(self.x), round(self.y), self.largura, self.altura)
        # Velocidade de caminhada: 300 pixels por segundo.
        self.velocidade_horizontal = 300.0
        # Começa sem subir nem cair.
        self.velocidade_vertical = 0.0
        # Começa sem andar para os lados.
        self.velocidade_x_atual = 0.0
        # A gravidade aumenta a velocidade da queda.
        self.gravidade = 1200.0
        # O pulo tem valor negativo porque, na tela, Y aumenta para baixo.
        self.forca_pulo = -650.0
        # Limita o tempo de cada atualização para evitar movimentos grandes demais.
        self.dt_maximo = 0.05
        # A física vai conferir se o Player está apoiado no chão.
        # Começa supondo que está no ar e confirma o apoio durante a verificação.
        self.no_chao = False
        self.olhando_para_esquerda = False
        self.estado_movimento = "PARADO"
        self.agachado = False
        self._intencao_agachar = False
        # Direção desejada: -1 esquerda, 0 parado, 1 direita.
        self._intencao_movimento_x = 0

        # Combate: vidas, invulnerabilidade e intervalo entre ataques.
        # O jogador começa com três vidas.
        self.vida_maxima = 3
        self.vida = self.vida_maxima
        self.duracao_invulnerabilidade_ms = 1000
        # Assim ele pode receber o primeiro dano logo no início.
        self.ultimo_dano_tempo = -self.duracao_invulnerabilidade_ms
        # Quantidade de dano que o golpe causa ao inimigo.
        self.dano_ataque = 25
        self.atacando = False
        # O golpe termina aos 270 ms; a primeira imagem prepara o soco.
        self.duracao_ataque_ms = 270
        # Precisa esperar 400 milissegundos para atacar novamente.
        self.tempo_recarga_ataque_ms = 400
        # Permite dar o primeiro golpe sem esperar.
        self.ultimo_ataque_tempo = -self.tempo_recarga_ataque_ms
        # Largura e altura da área que o golpe alcança.
        self.alcance_ataque_largura = 65
        # O golpe cobre também metade do corpo, para acertar inimigos muito próximos.
        self.sobreposicao_ataque = 30
        self.alcance_ataque_altura = 140
        # Sem golpe ativo, não existe caixa de ataque.
        self.hitbox_ataque = None
        # Cada novo golpe recebe um número diferente.
        self.id_ataque = 0
        # Guarda quem já foi atingido para não dar dano várias vezes no mesmo golpe.
        self._alvos_atingidos_no_ataque = set()
        self._atualizar_imagem_atual()





    # ==================== VIDA E PROTECAO ====================

    # Permite consultar o resultado como um atributo, sem chamar uma função.
    @property
    # O personagem está vivo enquanto tiver pelo menos uma vida.
    def esta_vivo(self):
        return self.vida > 0



    @property
    # Depois de receber dano, fica protegido por um segundo.
    def invulneravel(self):
        return self.esta_vivo and (
            # get_ticks() conta o tempo em milissegundos desde que o Pygame começou.
            pygame.time.get_ticks() - self.ultimo_dano_tempo
            < self.duracao_invulnerabilidade_ms
        )





    # ==================== CONTROLES E MOVIMENTACAO ====================

    # Define para onde o Player vai andar e para que lado vai olhar.
    def _definir_movimento(self, direcao):
        self._intencao_movimento_x = direcao
        # Velocidade negativa vai à esquerda; positiva vai à direita.
        self.velocidade_x_atual = direcao * self.velocidade_horizontal
        self.estado_movimento = "ANDANDO" if direcao else "PARADO"
        # Só muda o lado para o qual olha se estiver andando.
        if direcao:
            self.olhando_para_esquerda = direcao < 0



    # Cancela movimento, agachamento solicitado e ataque.
    def _parar_acoes(self):
        self._intencao_agachar = False
        self._definir_movimento(0)
        self._limpar_ataque()
        self.animacao.cancelar_ataque()



    # Confere quais teclas estão pressionadas a cada atualização.
    def processar_input(self, teclas, dt=0.0, plataformas=None):
        # Se estiver morto, ignora os comandos.
        if not self.esta_vivo:
            self._parar_acoes()
            return

        # S ou seta para baixo: pede para agachar.
        self._intencao_agachar = bool(teclas[pygame.K_s] or teclas[pygame.K_DOWN])
        # Só começa a agachar quando está no chão.
        if self._intencao_agachar and self.no_chao:
            self._aplicar_postura_agachado(True, plataformas)
        # Se já estiver agachado, tenta voltar a ficar em pé.
        elif self.agachado:
            self._aplicar_postura_agachado(False, plataformas)

        # Enquanto agachado, não anda, não pula nem inicia ataque.
        if self.agachado:
            self._definir_movimento(0)
            return

        # D vale 1, A vale -1. Se apertar as duas, o resultado é zero.
        direcao = int(bool(teclas[pygame.K_d])) - int(bool(teclas[pygame.K_a]))
        self._definir_movimento(direcao)
        # W ou espaço: tenta pular.
        if teclas[pygame.K_w] or teclas[pygame.K_SPACE]:
            self.pular()
        # J ou F: tenta atacar.
        if teclas[pygame.K_j] or teclas[pygame.K_f]:
            self.atacar()





    # ==================== AGACHAMENTO ====================

    # Monta uma caixa do tamanho do Player em pé para ver se há espaço acima.
    def pode_levantar(self, plataformas=None):
        em_pe = pygame.Rect(self.rect.x, self.rect.bottom - self.altura_normal,
                            self.largura, self.altura_normal)
        # colliderect verifica se dois retângulos se sobrepõem. Se bater em algo, não levanta.
        return not any(em_pe.colliderect(plat) for plat in plataformas or ())



    # Troca a altura do corpo sem mudar a posição dos pés.
    def _aplicar_postura_agachado(self, agachar, plataformas=None):
        # Não faz nada se já está na postura certa ou se não há espaço para levantar.
        if self.agachado == agachar or (not agachar and not self.pode_levantar(plataformas)):
            return
        # Guarda a posição dos pés antes de mudar a altura.
        base = self.rect.bottom
        self.altura = self.altura_agachado if agachar else self.altura_normal
        self.rect.height = self.altura
        # Coloca os pés de volta na mesma posição.
        self.rect.bottom = base
        self.y = float(self.rect.y)
        self.agachado = agachar





    # ==================== PULO E FISICA ====================

    # Só pula se estiver vivo, no chão e não estiver agachado.
    def pular(self):
        if self.esta_vivo and self.no_chao and not self.agachado:
            self.velocidade_vertical = self.forca_pulo
            # Marca que saiu do chão para impedir outro pulo no ar.
            self.no_chao = False



    # Move para os lados: velocidade vezes o tempo passado (dt, em segundos).
    def movimentar_horizontal(self, dt):
        self.x += self.velocidade_x_atual * dt
        # Atualiza a caixa de colisão com a posição arredondada.
        self.rect.x = round(self.x)



    # Depois de andar, confere se esbarrou em uma parede ou plataforma.
    def resolver_colisoes_horizontais(self, plataformas, largura_tela=LARGURA):
        for plat in plataformas or ():
            if self.rect.colliderect(plat):
                # Se vinha da esquerda, encosta o lado direito na parede.
                if self.velocidade_x_atual > 0:
                    self.rect.right = plat.left
                    self.x = float(self.rect.x)
                # Se vinha da direita, encosta o lado esquerdo na parede.
                elif self.velocidade_x_atual < 0:
                    self.rect.left = plat.right
                    self.x = float(self.rect.x)
        # Impede sair pelo lado esquerdo da tela.
        if self.rect.left < 0:
            self.rect.left = 0
            self.x = float(self.rect.x)
        # Impede sair pelo lado direito quando há um limite definido.
        if largura_tela is not None and self.rect.right > largura_tela:
            self.rect.right = largura_tela
            self.x = float(self.rect.x)



    # Aplica a gravidade e move o personagem para cima ou para baixo.
    def aplicar_fisica(self, dt):
        # Aumenta a velocidade para baixo aos poucos, mesmo durante o pulo.
        self.velocidade_vertical += self.gravidade * dt
        # Calcula a nova posição vertical.
        self.y += self.velocidade_vertical * dt
        self.rect.y = round(self.y)



    # Coloca os pés no topo da plataforma, para a queda e marca que está no chão.
    def _aterrissar(self, topo):
        self.rect.bottom = int(topo)
        self.y = float(self.rect.y)
        self.velocidade_vertical = 0.0
        self.no_chao = True



    # Confere se bateu no chão ou no teto após o movimento vertical.
    def resolver_colisoes_verticais(self, plataformas=None, chao_provisorio=None):
        self.no_chao = False
        if plataformas is not None:
            for plat in plataformas:
                if self.rect.colliderect(plat):
                    # Se estava caindo, pousa em cima da plataforma.
                    if self.velocidade_vertical > 0:
                        self._aterrissar(plat.top)
                    # Se estava subindo, encosta a cabeça embaixo da plataforma e para de subir.
                    elif self.velocidade_vertical < 0:
                        self.rect.top = plat.bottom
                        self.y = float(self.rect.y)
                        self.velocidade_vertical = 0.0

            # Sonda de um pixel mantém o apoio estável.
            if not self.no_chao and self.velocidade_vertical >= 0:
                # Cria uma cópia da caixa um pixel abaixo, sem mover o Player de verdade.
                sonda = self.rect.move(0, 1)
                for plat in plataformas:
                    if sonda.colliderect(plat) and self.rect.bottom <= plat.top:
                        self._aterrissar(plat.top)
                        break

        # Usa o chão padrão do jogo quando não foram passadas plataformas nem outro chão.
        limite = CHAO_Y if chao_provisorio is None and plataformas is None else chao_provisorio
        if limite is not None and self.rect.bottom >= limite:
            self._aterrissar(limite)





    # ==================== FUNCOES DE APOIO ====================

    # Mantém a chamada antiga disponível para quem usa a lista de plataformas.
    def resolver_colisoes_plataformas(self, lista_rects_chao):
        self.resolver_colisoes_verticais(plataformas=lista_rects_chao)



    # Aplica os limites laterais e, se informado, o chão provisório.
    def limitar_tela(self, largura_tela=LARGURA, altura_tela=ALTURA, chao_provisorio=None):
        self.resolver_colisoes_horizontais(None, largura_tela)
        if chao_provisorio is not None:
            self.resolver_colisoes_verticais(chao_provisorio=chao_provisorio)



    # Coloca a caixa de colisão nas coordenadas X e Y do personagem.
    def sincronizar_rect(self):
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)







    # ==================== COMBATE ====================

    # Encerra o golpe e retira sua área de dano.
    def _limpar_ataque(self):
        self.atacando = False
        self.hitbox_ataque = None



    # Tenta iniciar um golpe e retorna True se conseguir.
    def atacar(self):
        agora = pygame.time.get_ticks()
        # Não permite iniciar um ataque morto ou agachado.
        if not self.esta_vivo or self.agachado:
            return False
        # Se ainda não passou o tempo de espera, não inicia outro golpe.
        if agora - self.ultimo_ataque_tempo < self.tempo_recarga_ataque_ms:
            return False
        self.atacando = True
        self.ultimo_ataque_tempo = agora
        # Dá um novo número ao golpe.
        self.id_ataque += 1
        # Esquece os alvos do golpe anterior para poder acertá-los novamente.
        self._alvos_atingidos_no_ataque.clear()
        # Começa a animação de ataque desde a primeira imagem.
        self.animacao.iniciar_ataque(agora)
        tocar_som("ataque_player.wav")
        return True



    # Atualiza a área que pode causar dano enquanto o golpe estiver ativo.
    def atualizar_hitbox_ataque(self):
        if not self.esta_vivo or not self.atacando:
            self._limpar_ataque()
            return
        # A primeira imagem prepara o soco; da segunda até a sexta, ele pode acertar.
        tempo = pygame.time.get_ticks() - self.ultimo_ataque_tempo
        if tempo >= self.duracao_ataque_ms:
            self._limpar_ataque()
            return
        if tempo < self.intervalo_animacao_ataque_ms:
            self.hitbox_ataque = None
            return
        largura = self.alcance_ataque_largura + self.sobreposicao_ataque
        altura = min(self.alcance_ataque_altura, self.rect.height)
        # Coloca a caixa de ataque à frente do personagem, conforme o lado para o qual olha.
        x = (self.rect.left - self.alcance_ataque_largura if self.olhando_para_esquerda
             else self.rect.right - self.sobreposicao_ataque)
        # Centraliza a caixa de ataque na altura do corpo.
        self.hitbox_ataque = pygame.Rect(x, self.rect.centery - altura // 2, largura, altura)



    # Entrega ao código dos inimigos as informações necessárias para detectar o golpe.
    def obter_dados_ataque(self):
        ativo = self.esta_vivo and self.atacando and self.hitbox_ataque is not None
        return {"ativo": ativo, "hitbox": self.hitbox_ataque if ativo else None,
                "dano": self.dano_ataque, "id_ataque": self.id_ataque}



    # Autoriza o dano apenas uma vez por alvo durante o mesmo golpe.
    def registrar_acerto_ataque(self, alvo):
        if not (self.esta_vivo and self.atacando and self.hitbox_ataque is not None):
            return False
        # Usa o próprio ID informado ou identifica o objeto pelo seu endereço lógico.
        chave = alvo if isinstance(alvo, (int, str)) else id(alvo)
        # Se já acertou esse alvo, não permite repetir o dano.
        if chave in self._alvos_atingidos_no_ataque:
            return False
        self._alvos_atingidos_no_ataque.add(chave)
        return True



    # Recebe dano de um inimigo e informa se o personagem morreu.
    def receber_dano(self, quantidade=1):
        vida_antes = self.vida
        # Cada dano válido remove uma vida, independentemente do valor.
        # Aceita números, mas não aceita textos ou True/False.
        valido = isinstance(quantidade, (int, float)) and not isinstance(quantidade, bool)
        # Ignora infinito e NaN, que não representam um dano real.
        if valido and isinstance(quantidade, float):
            valido = math.isfinite(quantidade)
        # Só perde vida se o dano for positivo e não estiver protegido.
        if valido and quantidade > 0 and self.esta_vivo and not self.invulneravel:
            # Tira uma vida, sem ultrapassar os limites de zero e vida máxima.
            self.vida = max(0, min(self.vida_maxima, self.vida - 1))
            # Guarda a hora do dano para começar o tempo de proteção.
            self.ultimo_dano_tempo = pygame.time.get_ticks()
            if not self.esta_vivo:
                self._limpar_ataque()
        # Toca o som só quando perdeu vida de verdade (não durante a invulnerabilidade).
        if self.vida < vida_antes:
            tocar_som("morte_player.wav" if not self.esta_vivo else "dano_player.wav")
        if not self.esta_vivo:
            self._intencao_agachar = False
            self._definir_movimento(0)
            self.animacao.cancelar_ataque()
        # True significa que morreu; False significa que ainda está vivo.
        return not self.esta_vivo





    # ==================== ANIMACOES ====================

    # Pega a imagem correta da animação e do lado para o qual olha.
    def _atualizar_imagem_atual(self):
        self.imagem = self.animacao.obter_imagem_atual(self.olhando_para_esquerda)



    # Escolhe qual animação combina com a situação do personagem.
    def atualizar_estado_animacao(self):
        self.animacao.atualizar_estado_animacao(
            self.esta_vivo, self.no_chao, self.agachado, self.estado_movimento)



    # Avança as imagens da animação e atualiza a imagem que será desenhada.
    def atualizar_animacao(self):
        self.animacao.atualizar_animacao(
            self.esta_vivo, self.no_chao, self.agachado, self.estado_movimento)
        self._atualizar_imagem_atual()







    # ==================== ATUALIZACAO DO PLAYER ====================

    # Método chamado pelo jogo a cada quadro para atualizar o Player.
    def atualizar(self, teclas=None, dt=None, largura_tela=LARGURA,
                  altura_tela=ALTURA, chao_provisorio=None, plataformas=None):
        # Se não receber as teclas, consulta o teclado pelo Pygame.
        teclas = pygame.key.get_pressed() if teclas is None else teclas
        # Se não receber o tempo, usa a duração esperada de um quadro.
        dt = 1.0 / FPS if dt is None else dt
        # Mantém o tempo entre zero e 0,05 segundo.
        try:
            dt = float(dt)
        except (TypeError, ValueError, OverflowError):
            dt = 0.0
        # Um tempo inválido não deve mover o personagem nem derrubar o jogo.
        dt = min(max(dt, 0.0), self.dt_maximo) if math.isfinite(dt) else 0.0

        # Eixos separados evitam confundir paredes com o chão.
        # 1. Lê os comandos do jogador.
        self.processar_input(teclas, dt, plataformas)
        # 2. Anda para os lados e resolve as colisões laterais.
        self.movimentar_horizontal(dt)
        self.resolver_colisoes_horizontais(plataformas, largura_tela)
        # 3. Aplica gravidade, pulo e colisões com chão/teto.
        # Guarda a caixa antes da queda para detectar plataformas finas no caminho.
        anterior = self.rect.copy()
        self.aplicar_fisica(dt)
        if plataformas is not None:
            # Se atravessou uma plataforma entre dois quadros, para na primeira que encontrou.
            if self.velocidade_vertical > 0:
                cruzadas = [plat for plat in plataformas
                            if anterior.bottom <= plat.top <= self.rect.bottom
                            and self.rect.left < plat.right and self.rect.right > plat.left]
                if cruzadas:
                    self._aterrissar(min(plat.top for plat in cruzadas))
            elif self.velocidade_vertical < 0:
                cruzadas = [plat for plat in plataformas
                            if self.rect.top <= plat.bottom <= anterior.top
                            and self.rect.left < plat.right and self.rect.right > plat.left]
                if cruzadas:
                    self.rect.top = max(plat.bottom for plat in cruzadas)
                    self.y = float(self.rect.y)
                    self.velocidade_vertical = 0.0
        self.resolver_colisoes_verticais(plataformas, chao_provisorio)
        # 4. Atualiza a área do golpe.
        self.atualizar_hitbox_ataque()
        # 5. Escolhe a animação e atualiza a imagem.
        self.atualizar_estado_animacao()
        self.atualizar_animacao()


    # ==================== DESENHO NA TELA ====================

    # Mostra o personagem na tela e, se solicitado, suas caixas de colisão.
    def desenhar(self, tela, depuracao=False):

        self._atualizar_imagem_atual()

        imagem_desenho = self.imagem

        if self.invulneravel:

            tempo_decorrido = pygame.time.get_ticks() - self.ultimo_dano_tempo

            # Alterna entre visível e invisível a cada 100 ms.
            fase_piscar = (tempo_decorrido // 100) % 2

            if fase_piscar == 1:
                imagem_desenho = None

            else:
                # Cria uma cópia para não alterar o sprite original.
                imagem_desenho = self.imagem.copy()

                # Aplica uma tonalização vermelha.
                imagem_desenho.fill(
                    (255, 70, 70, 255),
                    special_flags=pygame.BLEND_RGBA_MULT
                )

        if imagem_desenho is not None:

            x = self.rect.centerx - imagem_desenho.get_width() // 2
            y = self.rect.bottom - imagem_desenho.get_height()

            tela.blit(imagem_desenho, (x, y))

        if depuracao:

            cor = (255, 220, 0) if self.invulneravel else (0, 255, 0)

            pygame.draw.rect(tela, cor, self.rect, 2)

            if self.hitbox_ataque is not None:
                pygame.draw.rect(tela, (255, 50, 50), self.hitbox_ataque, 2)