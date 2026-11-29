import pygame

class Coletaveis(pygame.sprite.Sprite):

    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.image.load('assets/coletaveis/coracao.png')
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
