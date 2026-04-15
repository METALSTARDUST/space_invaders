import sys
import pygame

def checa_eventos(ship):
    #verifica eventos de teclado e mouse
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            checa_keydown(event, ship)
        elif event.type == pygame.KEYUP:
            checa_keyup(event, ship)


def checa_keydown(event, ship):
    #responde a teclas pressionadas
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_q:
        sys.exit()


def checa_keyup(event, ship):
    #responde a teclas soltas
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False


def atualiza_tela(configuracoesDoJogo, screen, ship):
    #atualiza as imagens da tela e alterna para uma nova tela
    screen.fill(configuracoesDoJogo.bg_color)
    #desenha a nave
    ship.blitme()
    #deixa a tela mais recente possivel
    pygame.display.flip()
