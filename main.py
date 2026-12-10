import random
import pygame
from constants import LARGURA, ALTURA, FPS
from classes.inimigo import Aspirador, Drone, Humanoide
from classes.player import Player
from classes.coletaveis import Coletaveis
from classes.interface import Interface
from classes.cenario import Cenario
from utils.colision import Colision  # <-- Importação atualizada
from sys import exit
from utils.audio import tocar_musica, tocar_som
from classes.menu import Menu
from classes.menu_pausa import MenuPausa

class Main:
    TIPOS_INIMIGOS = [Aspirador, Drone, Humanoide]
    MAX_INIMIGOS = 3

    # --- spawn dos inimigos (mexa aqui para ajustar a dificuldade) ---
    SPAWN_MIN = 2 * FPS          # espera mínima entre inimigos: 2 s
    SPAWN_MAX = 4 * FPS          # espera máxima entre inimigos: 4 s
    DISTANCIA_MINIMA_SPAWN = 450 # não nasce outro do mesmo lado se o último ainda estiver a menos de 450 px da borda
    CHANCE_DIREITA = 0.25        # chance de o inimigo vir pela esquerda, andando para a direita (0 = nunca)
    

    def __init__(self, player, interface, tela):
        self.inimigos = []
        self.player = player
        self.player.vida_maxima = 4
        self.player.vida = self.player.vida_maxima
        self.coletavel = []
        self.tempo_velocidade = None
        self.tempo_inicio_vitoria = None
        self.DURACAO_VELOCIDADE = 8000
        self.ESPERA_VITORIA = 500

        self.SPAWN_MIN_COLETAVEL = 5 * FPS
        self.SPAWN_MAX_COLETAVEL = 9 * FPS
        self.tempo_espera_coletavel = 0
        self.bonus_iniciais = ['vida', 'velocidade']

        self.ESPERA_COLETAVEL = random.randint(
            self.SPAWN_MIN_COLETAVEL,
            self.SPAWN_MAX_COLETAVEL
        )

        self.botoes = {
    'continuar': pygame.Rect(320, 250, 642, 86),
    'resetar': pygame.Rect(320, 360, 642, 86),
    'sair': pygame.Rect(320, 470, 642, 86)}

        self.interface = interface
        self.tela = tela
        self.menu_pausa = MenuPausa()
        self.estado = 'jogando'
        self.velocidade_mundo = 3
        self.tempo_espera = 0
        self.ESPERA_FRAMES = random.randint(self.SPAWN_MIN, self.SPAWN_MAX)
        self.cenario1 = Cenario(0, 0)
        self.cenario2 = Cenario(0, 0)
        self.cenario2.rect.x = self.cenario1.rect.right

    def lado_livre(self, direcao):
        """False se já existe um inimigo do mesmo lado ainda perto da borda onde o novo nasceria."""
        for inimigo in self.inimigos:
            if inimigo.direcao != direcao:
                continue
            if direcao == -1 and inimigo.rect.left > LARGURA - self.DISTANCIA_MINIMA_SPAWN:
                return False
            if direcao == 1 and inimigo.rect.right < self.DISTANCIA_MINIMA_SPAWN:
                return False
        return True

    def coordena_inimigo(self):
        for inimigo in self.inimigos[:]:
            inimigo.atualizar(self.velocidade_mundo, self.player.rect)
            if inimigo.deve_remover():
                self.inimigos.remove(inimigo)

        self.tempo_espera += 1
        if self.tempo_espera >= self.ESPERA_FRAMES:
            direcao = 1 if random.random() < self.CHANCE_DIREITA else -1
            if len(self.inimigos) < self.MAX_INIMIGOS and self.lado_livre(direcao):
                tipo = random.choice(self.TIPOS_INIMIGOS)
                self.inimigos.append(tipo(direcao=direcao))
            self.tempo_espera = 0
            self.ESPERA_FRAMES = random.randint(self.SPAWN_MIN, self.SPAWN_MAX)

    def coordena_colisoes(self):
        for inimigo in self.inimigos:
            colisor = Colision(self.player, inimigo, None)
            colisor.verificar_ataque_player()
            colisor.verificar_ataque_inimigo()
            colisor.verificar_colisao_corpo()

        # Precisamos conferir se o coletável ainda existe antes de testar as colisões.
        if self.coletavel:
            colidiu = Colision(self.player, None, self.coletavel)
            coletavel_atingido = colidiu.verificar_colisao_coletavel()

            if coletavel_atingido is not None:
                tipo = coletavel_atingido.tipo_coletavel

                if tipo == 'vida':
                    self.player.vida = min(
                        self.player.vida + 1,
                        self.player.vida_maxima
                    )
                    self.interface.itens_vida += 1

                elif tipo == 'velocidade':

                    if self.tempo_velocidade is None:
                            
                        self.velocidade_mundo += 8
                        self.player.velocidade_horizontal += 300
                        

                    self.tempo_velocidade = pygame.time.get_ticks()
                    self.interface.itens_velocidade += 1
                elif tipo == 'letraC':
                    self.interface.letras["C"] = True

                elif tipo == 'letraI':
                    self.interface.letras["I"] = True

                elif tipo == 'letraN':
                    self.interface.letras["N"] = True

                self.coletavel.remove(coletavel_atingido)

    def gerar_coletavel(self):
        # Enquanto houver bônus na fila, eles saem primeiro e na ordem fixa.
        if self.bonus_iniciais:
            tipo = self.bonus_iniciais.pop(0)
        else:
            # Depois disso, só letras: sorteia entre as que ainda faltam.
            letras_disponiveis = [
                f'letra{letra}'
                for letra in 'CIN'
                if not self.interface.letras[letra]
            ]

            # Evita gerar outra cópia de uma letra que já está na tela.
            letras_na_tela = [
                getattr(coletavel, 'tipo_coletavel', None)
                for coletavel in self.coletavel
            ]

            letras_disponiveis = [
                letra for letra in letras_disponiveis
                if letra not in letras_na_tela
            ]

            # Se não há letra para gerar agora, não gera nada.
            if not letras_disponiveis:
                return

            tipo = random.choice(letras_disponiveis)

        # Escolhe diretamente uma das três alturas possíveis.
        y = random.choice([
            ALTURA // 2 - 80,
            ALTURA // 2,
            ALTURA // 2 + 80
        ])

        # Cria o coletável depois da borda direita da tela.
        novo_coletavel = Coletaveis(
            tipo,
            LARGURA + 100,
            y
        )

        self.coletavel.append(novo_coletavel)

    def atualizar_spawn_coletaveis(self):
        if self.estado != 'jogando':
            self.tempo_inicio_vitoria = None
            self.ESPERA_VITORIA = 2000
            return

        self.tempo_espera_coletavel += 1

        if self.tempo_espera_coletavel >= self.ESPERA_COLETAVEL:
            self.gerar_coletavel()

            # Reinicia o contador.
            self.tempo_espera_coletavel = 0

            # Sorteia um novo intervalo.
            self.ESPERA_COLETAVEL = random.randint(
                self.SPAWN_MIN_COLETAVEL,
                self.SPAWN_MAX_COLETAVEL
            )

    def desenhar(self):

        if self.estado == "jogando":
            self.cenario1.desenha_cenario(self.tela)
            self.cenario2.desenha_cenario(self.tela)

            for coletaveis in self.coletavel:
                coletaveis.desenhar_coletavel(self.tela)

            for inimigo in self.inimigos:
                inimigo.desenhar(self.tela)

            self.player.desenhar(self.tela)
            self.interface.desenhar(self.tela)

        elif self.estado == 'pausado':
            self.menu_pausa.desenhar(self.tela)

        elif self.estado in ('vitoria', 'derrota'):
            self.tela.fill((12, 5, 30))
            self.interface.desenhar_tela_final(
                self.tela,
                self.estado
            )

    # Define o estado do jogo com base na vida e se coletou as letras.
    def verificar_estado(self):
        if self.player.vida <= 0:
            self.estado = 'derrota'

        elif all(self.interface.letras.values()):
            if self.tempo_inicio_vitoria is None:
                self.tempo_inicio_vitoria = pygame.time.get_ticks()

    def atualizar_vitoria(self):
        if self.tempo_inicio_vitoria is not None:
            tempo_atual = pygame.time.get_ticks()

            if tempo_atual - self.tempo_inicio_vitoria >= self.ESPERA_VITORIA:
                self.estado = 'vitoria'

    def atualizar_velocidade(self):
        if self.tempo_velocidade is not None:

            tempo_atual = pygame.time.get_ticks()

            if tempo_atual - self.tempo_velocidade >= self.DURACAO_VELOCIDADE:

                # Restaura as velocidades anteriores.
                self.velocidade_mundo -= 8
                self.player.velocidade_horizontal -= 300

                # Desativa o bônus.
                self.tempo_velocidade = None

    def atualizar(self, dt):
        if self.estado != 'jogando':
            return

        self.cenario1.atualizar(self.cenario2)
        self.cenario2.atualizar(self.cenario1)

        # Percorre toda a lista de coletáveis.
        for coletaveis in self.coletavel[:]:
            if coletaveis.atualizar():
                self.coletavel.remove(coletaveis)

        self.atualizar_spawn_coletaveis()

        self.coordena_inimigo()
        self.player.atualizar(pygame.key.get_pressed(), dt)
        self.coordena_colisoes()
        self.atualizar_velocidade()
        self.interface.vidas = self.player.vida
        self.verificar_estado()
        self.verificar_estado()
        self.atualizar_vitoria()

pygame.init()
tocar_musica("tema.ogg")
tela = pygame.display.set_mode((LARGURA, ALTURA))

menu = Menu(tela)
inicio = None

relogio = pygame.time.Clock()
pygame.display.set_caption('Escape from CIn')

rodando = True


while rodando:
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        # Estamos no menu inicial.
        elif inicio is None:
            acao = menu.tratar_evento(evento)

            if acao == "jogar":
                jogador = Player()
                interfaces = Interface()
                inicio = Main(jogador, interfaces, tela)

            elif acao == "sair":
                rodando = False

        # Estamos dentro do jogo.
        else:

            # Alternar entre jogo e pausa com ESC.
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:

                if inicio.estado == 'jogando':
                    inicio.estado = 'pausado'

                elif inicio.estado == 'pausado':
                    inicio.estado = 'jogando'

            # Processar cliques do mouse.
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

                # Estamos na tela de pausa.
                if inicio.estado == 'pausado':

                    acao = inicio.menu_pausa.processar_evento(evento)

                    if acao == 'continuar':
                        inicio.estado = 'jogando'

                    elif acao == 'resetar':
                        jogador = Player()
                        interfaces = Interface()
                        inicio = Main(jogador, interfaces, tela)

                    elif acao == 'sair':
                        rodando = False

                # Estamos nas telas finais.
                elif inicio.estado in ('vitoria', 'derrota'):

                    retry_rect = inicio.interface.retry_rect
                    quit_rect = inicio.interface.quit_rect

                    if retry_rect is not None and retry_rect.collidepoint(evento.pos):
                        jogador = Player()
                        interfaces = Interface()
                        inicio = Main(jogador, interfaces, tela)

                    elif quit_rect is not None and quit_rect.collidepoint(evento.pos):
                        rodando = False

    if not rodando:
        break

    dt = relogio.tick(FPS)

    # Desenha o menu ou o jogo.
    if inicio is None:
        menu.desenhar()
    else:
        inicio.atualizar(dt / 1000)
        inicio.desenhar()

    pygame.display.flip()

pygame.quit()
exit()
