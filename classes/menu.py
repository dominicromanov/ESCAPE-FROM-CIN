from pathlib import Path

import pygame


class Menu:

    def __init__(self, tela):
        self.tela = tela
        self.largura, self.altura = tela.get_size()

        raiz_projeto = Path(__file__).resolve().parent.parent
        pasta_imagens = raiz_projeto / "assets" / "images" / "MENU"

        self.fundo = pygame.image.load(
            str(pasta_imagens / "fundo_menu.png")
        ).convert()

        self.painel = pygame.image.load(
            str(pasta_imagens / "painel.png")
        ).convert_alpha()

        self.botao_normal = pygame.image.load(
            str(pasta_imagens / "botao_normal.png")
        ).convert_alpha()

        self.botao_hover = pygame.image.load(
            str(pasta_imagens / "botao_hover.png")
        ).convert_alpha()

        self.tela_controles = pygame.image.load(
            str(pasta_imagens / "tela_controles.png")
        ).convert_alpha()
        self.tela_controles = pygame.transform.scale(
            self.tela_controles, (self.largura, self.altura)
        )

        # Estado atual do menu: tela principal ou tela de controles.
        self.estado_tela = "principal"

        self.painel_rect = self.painel.get_rect(
            center=(self.largura // 2, self.altura // 2)
        )

        centro_x = self.largura // 2

        # Os três botões têm espaçamento suficiente para não se sobreporem.
        altura_centro = self.altura // 2
        self.jogar_rect = self.botao_normal.get_rect(
            center=(centro_x, altura_centro - 5)
        )
        self.controles_rect = self.botao_normal.get_rect(
            center=(centro_x, altura_centro + 85)
        )
        self.sair_rect = self.botao_normal.get_rect(
            center=(centro_x, altura_centro + 175)
        )

        # Área clicável do botão VOLTAR desenhado na imagem de controles.
        self.voltar_controles_rect = pygame.Rect(
            int(self.largura * 0.35),
            int(self.altura * 0.83),
            int(self.largura * 0.30),
            int(self.altura * 0.11)
        )

        self.fonte_titulo = pygame.font.Font(None, 62)
        self.fonte_botoes = pygame.font.Font(None, 43)
        self.cor_texto = (255, 224, 157)

    def desenhar_texto_centralizado(self, texto, fonte, centro, cor):
        texto_surface = fonte.render(texto, True, cor)
        texto_rect = texto_surface.get_rect(center=centro)
        self.tela.blit(texto_surface, texto_rect)

    def desenhar_botao(self, texto, rect):
        mouse_pos = pygame.mouse.get_pos()
        imagem = (
            self.botao_hover
            if rect.collidepoint(mouse_pos)
            else self.botao_normal
        )

        self.tela.blit(imagem, rect)
        self.desenhar_texto_centralizado(
            texto,
            self.fonte_botoes,
            rect.center,
            self.cor_texto,
        )

    def desenhar(self):
        # A tela de controles substitui temporariamente o menu principal.
        if self.estado_tela == "controles":
            self.tela.blit(self.tela_controles, (0, 0))
            return

        self.tela.blit(self.fundo, (0, 0))
        self.tela.blit(self.painel, self.painel_rect)

        self.desenhar_texto_centralizado(
            "ESCAPE FROM CIn",
            self.fonte_titulo,
            (self.largura // 2, self.altura // 2 - 105),
            self.cor_texto,
        )

        # Os três botões são desenhados no menu principal.
        self.desenhar_botao("JOGAR", self.jogar_rect)
        self.desenhar_botao("CONTROLES", self.controles_rect)
        self.desenhar_botao("SAIR", self.sair_rect)

    def tratar_evento(self, evento):
        # Eventos da tela de controles.
        if self.estado_tela == "controles":
            if evento.type == pygame.KEYDOWN and evento.key in (
                pygame.K_ESCAPE, pygame.K_BACKSPACE
            ):
                self.estado_tela = "principal"
                return None

            if (
                evento.type == pygame.MOUSEBUTTONDOWN
                and evento.button == 1
                and self.voltar_controles_rect.collidepoint(evento.pos)
            ):
                self.estado_tela = "principal"

            return None

        # Eventos do menu principal.
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.jogar_rect.collidepoint(evento.pos):
                return "jogar"

            if self.controles_rect.collidepoint(evento.pos):
                self.estado_tela = "controles"
                return None

            if self.sair_rect.collidepoint(evento.pos):
                return "sair"

        return None