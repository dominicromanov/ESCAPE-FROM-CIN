import pygame
from constants import LARGURA, ALTURA


class MenuPausa:

    def __init__(self):
        # Carrega a imagem da tela de pausa.
        self.imagem = pygame.image.load(
            'assets/images/TELAS/pausa.png'
        ).convert_alpha()

        self.imagem = pygame.transform.scale(
            self.imagem, (LARGURA, ALTURA)
        )

        #define areas clicaveis
        self.botoes = {
    'continuar': pygame.Rect(320, 250, 642, 86),
    'resetar': pygame.Rect(320, 360, 642, 86),
    'sair': pygame.Rect(320, 470, 642, 86)}

    def processar_evento(self, evento):

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

            posicao_mouse = evento.pos

            for acao, retangulo in self.botoes.items():

                if retangulo.collidepoint(posicao_mouse):
                    return acao

        return None

    def desenhar(self, tela):
        tela.blit(self.imagem, (0, 0))
