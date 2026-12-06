import pygame

class Coletaveis(pygame.sprite.Sprite):

    def __init__(self, tipo_coletavel, x, y):
        super().__init__()
        self.tipo_coletavel = tipo_coletavel

        coletaveis_dicio = {'vida': 'assets/coletaveis/coracao.png',
                            'velocidade': 'assets/coletaveis/velocidade.png',
                            'letraC':'assets/coletaveis/letra_c.png',
                            'letraI':'assets/coletaveis/letra_i.png',
                            'letraN':'assets/coletaveis/letra_n.png' }

        if tipo_coletavel in coletaveis_dicio:

            self.image = pygame.image.load(coletaveis_dicio[tipo_coletavel])
            self.image = pygame.transform.scale(self.image, (58, 58))
            self.rect = self.image.get_rect()

            self.rect.x = x
            self.rect.y = y


    def desenhar_coletavel(self, tela):

        tela.blit(self.image, self.rect)

    def atualizar(self):

        self.rect.x -=3

        saiu_tela = False

        if self.rect.right <=0:
            saiu_tela = True

        return saiu_tela