import sys
import pygame

def checa_eventos(ship):

    for event in pygame.event.get():

        for even in pygame.event.get():
            if even.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


def atualiza_tela(configuracoesDoJogo, screen, ship):
    #atualiza as imagens da tela e alterna para uma nova tela
    screen.fill(configuracoesDoJogo.bg_color)
    #desenha a nave
    ship.blitme()
    #deixa a tela mais recente possivel
    pygame.display.flip()
