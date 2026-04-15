import os
import pygame

class Ship():
    #inicializa a nave e coloca sua posição inicial
    def __init__(self, screen):
        #carregamento da tela do jogo
        self.screen = screen
        #carregamento da imagem da nave
        ship_dir = os.path.dirname(os.path.abspath(__file__))
        self.image = pygame.image.load(os.path.join(ship_dir, 'ship.bmp'))

        #coletando o retângulo da imagem da tela
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #coincidindo a posição central da imagem com a posição central da tela
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

    def blitme(self):
        #desenha a nave na posição inicial
        self.screen.blit(self.image, self.rect)
