import pygame

class Ship():
    #inicializa a nave e coloca sua posição inicial
    def __init__(self, configuracoesDoJogo, screen):
        #carregamento da tela do jogo
        self.screen = screen
        #carregamento da imagem da nave
        self.image = pygame.image.load('ship.bmp')
        self.configuracoesDoJogo = configuracoesDoJogo

        #coletando o retângulo da imagem da tela
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #coincidindo a posição central da imagem com a posição central da tela
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        #armazena um valor decimal para o centro da nave
        self.center = float(self.rect.centerx)

        #flags de movimentação
        self.moving_right = False
        self.moving_left = False

    def update(self):
        #atualiza a posição da nave com base nas flags de movimentação
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.configuracoesDoJogo.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.center -= self.configuracoesDoJogo.ship_speed

        #atualiza o atributo rect a partir de self.center
        self.rect.centerx = self.center

    def blitme(self):
        #desenha a nave na posição atual
        self.screen.blit(self.image, self.rect)
