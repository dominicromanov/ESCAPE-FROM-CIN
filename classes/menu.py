import os
import pygame

from constants import LARGURA, ALTURA


class Menu:
    def __init__(self, tamanho_tela):
        raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        pasta_imagens = os.path.join(raiz, "assets", "images", "menu")
        pasta_fontes = os.path.join(raiz, "assets", "fontes")

        self.fundo = pygame.image.load(
            os.path.join(pasta_imagens, "fundo_menu.png")
        ).convert()

        self.botao_normal = pygame.image.load(
            os.path.join(pasta_imagens, "botao_normal.png")
        ).convert_alpha()

        self.botao_hover = pygame.image.load(
            os.path.join(pasta_imagens, "botao_hover.png")
        ).convert_alpha()

        self.painel = pygame.image.load(
            os.path.join(pasta_imagens, "painel.png")
        ).convert_alpha()

        caminho_fonte = os.path.join(pasta_fontes, "Exo2.ttf")
        self.fonte_titulo = pygame.font.Font(caminho_fonte, 54)
        self.fonte_titulo.set_bold(True)
        self.fonte_botao = pygame.font.Font(caminho_fonte, 25)
        self.fonte_botao.set_bold(True)
        self.fonte_texto = pygame.font.Font(caminho_fonte, 21)
        self.fonte_texto.set_bold(True)
        self.fonte_pequena = pygame.font.Font(caminho_fonte, 17)

        self.largura, self.altura = tamanho_tela
        self.botoes = []

    def _texto_centralizado(self, tela, texto, fonte, y, cor=(248, 231, 255)):
        imagem = fonte.render(texto, True, cor)
        tela.blit(imagem, imagem.get_rect(center=(self.largura // 2, y)))

    def _desenhar_fundo(self, tela):
        fundo = pygame.transform.smoothscale(
            self.fundo, (self.largura, self.altura)
        )
        tela.blit(fundo, (0, 0))

        # Faixa superior cobre a HUD que aparece na imagem de referência.
        faixa = pygame.Surface((self.largura, 178), pygame.SRCALPHA)
        faixa.fill((12, 5, 39, 238))
        tela.blit(faixa, (0, 0))

        pygame.draw.line(tela, (153, 72, 225), (0, 176),
                         (self.largura, 176), 3)

    def _desenhar_titulo(self, tela):
        sombra = self.fonte_titulo.render("ESCAPE FROM CIn", True, (10, 3, 30))
        titulo = self.fonte_titulo.render("ESCAPE FROM CIn", True, (255, 221, 153))
        rect = titulo.get_rect(center=(self.largura // 2, 76))
        tela.blit(sombra, rect.move(4, 5))
        tela.blit(titulo, rect)
        subtitulo = self.fonte_pequena.render(
            "CENTRO DE INFORMÁTICA  •  UFPE", True, (205, 169, 245)
        )
        tela.blit(subtitulo, subtitulo.get_rect(center=(self.largura // 2, 132)))

    def _desenhar_botoes(self, tela, opcoes, centro_y, largura=430, altura=76, espacamento=88):
        self.botoes = []
        mouse = pygame.mouse.get_pos()
        inicio = centro_y - ((len(opcoes) - 1) * espacamento) // 2

        for indice, (texto, acao) in enumerate(opcoes):
            y = inicio + indice * espacamento
            rect = pygame.Rect(
                (self.largura - largura) // 2, y - altura // 2,
                largura, altura
            )
            hover = rect.collidepoint(mouse)
            imagem = self.botao_hover if hover else self.botao_normal
            imagem = pygame.transform.smoothscale(imagem, rect.size)
            tela.blit(imagem, rect)

            cor = (255, 238, 190) if hover else (239, 225, 255)
            texto_img = self.fonte_botao.render(texto, True, cor)
            tela.blit(texto_img, texto_img.get_rect(center=rect.center))
            self.botoes.append((rect, acao))

    def _desenhar_painel(self, tela, titulo, linhas):
        largura = min(800, self.largura - 100)
        altura = min(490, self.altura - 100)
        painel = pygame.transform.smoothscale(self.painel, (largura, altura))
        rect = painel.get_rect(center=(self.largura // 2, self.altura // 2 + 25))
        tela.blit(painel, rect)

        self._texto_centralizado(tela, titulo, self.fonte_titulo, rect.top + 75)

        y = rect.top + 155
        for linha in linhas:
            self._texto_centralizado(tela, linha, self.fonte_texto, y)
            y += 42

    def desenhar_menu_inicial(self, tela):
        self._desenhar_fundo(tela)
        self._desenhar_titulo(tela)
        self._desenhar_botoes(
            tela,
            [("JOGAR", "jogar"), ("INSTRUÇÕES", "instrucoes"),
             ("SAIR", "sair")],
            centro_y=440, espacamento=90
        )

    def desenhar_pausa(self, tela):
        camada = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
        camada.fill((7, 3, 25, 190))
        tela.blit(camada, (0, 0))
        self._desenhar_painel(tela, "PAUSADO", [])
        self._desenhar_botoes(
            tela, [("CONTINUAR", "continuar"), ("REINICIAR", "reiniciar"),
                   ("MENU INICIAL", "menu")],
            centro_y=self.altura // 2 + 75, espacamento=88
        )

    def desenhar_instrucoes(self, tela):
        self._desenhar_fundo(tela)
        self._desenhar_painel(
            tela, "INSTRUÇÕES",
            ["A / D  -  MOVER", "W ou ESPAÇO  -  PULAR",
             "S  -  AGACHAR", "J ou F  -  ATACAR",
             "ESC  -  PAUSAR"]
        )
        self._desenhar_botoes(tela, [("VOLTAR", "voltar")],
                              centro_y=self.altura - 85, espacamento=80)

    def desenhar_creditos(self, tela):
        self._desenhar_fundo(tela)
        self._desenhar_painel(
            tela, "CRÉDITOS",
            ["ESCAPE FROM CIn", "Projeto desenvolvido para a disciplina de IP",
             "Centro de Informática - UFPE"]
        )
        self._desenhar_botoes(tela, [("VOLTAR", "voltar")],
                              centro_y=self.altura - 85, espacamento=80)

    def desenhar_resultado(self, tela, titulo):
        self._desenhar_fundo(tela)
        self._desenhar_painel(
            tela, titulo,
            ["Sua partida terminou.", "Tente novamente e escape do CIn!"]
        )
        self._desenhar_botoes(
            tela, [("TENTAR NOVAMENTE", "reiniciar"),
                   ("MENU INICIAL", "menu")],
            centro_y=self.altura - 155, espacamento=88
        )

    def processar_evento(self, evento, estado):
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for rect, acao in self.botoes:
                if rect.collidepoint(evento.pos):
                    return acao

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN and estado == "menu":
                return "jogar"
            if evento.key == pygame.K_RETURN and estado == "pausado":
                return "continuar"

        return None
