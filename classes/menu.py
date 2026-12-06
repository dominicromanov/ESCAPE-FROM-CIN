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

        self.painel_rect = self.painel.get_rect(
            center=(self.largura // 2, self.altura // 2)
        )

        centro_x = self.largura // 2
        self.jogar_rect = self.botao_normal.get_rect(
            center=(centro_x, self.altura // 2 + 20)
        )
        self.sair_rect = self.botao_normal.get_rect(
            center=(centro_x, self.altura // 2 + 120)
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
        imagem = self.botao_hover if rect.collidepoint(mouse_pos) else self.botao_normal

        self.tela.blit(imagem, rect)
        self.desenhar_texto_centralizado(
            texto,
            self.fonte_botoes,
            rect.center,
            self.cor_texto,
        )

    def desenhar(self):
        self.tela.blit(self.fundo, (0, 0))
        self.tela.blit(self.painel, self.painel_rect)

        self.desenhar_texto_centralizado(
            "ESCAPE FROM CIn",
            self.fonte_titulo,
            (self.largura // 2, self.altura // 2 - 105),
            self.cor_texto,
        )

        self.desenhar_botao("JOGAR", self.jogar_rect)
        self.desenhar_botao("SAIR", self.sair_rect)

    def tratar_evento(self, evento):
     
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.jogar_rect.collidepoint(evento.pos):
                return "jogar"

            if self.sair_rect.collidepoint(evento.pos):
                return "sair"

        return None
