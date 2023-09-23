import sys
import pygame
from configuracoes import Settings
from nave import Ship
import funcoesDoJogo as funcoes

def run_game():
    pygame.init()
    configuracoesDoJogo = Settings()

    screen = pygame.display.set_mode((configuracoesDoJogo.screen_width, configuracoesDoJogo.screen_height))
    pygame.display.set_caption("Space Invaders")

    ship = Ship(screen)  #Cria a nave

    while True:
        funcoes.checa_eventos(ship)
        funcoes.atualiza_tela(configuracoesDoJogo, screen, ship)


run_game()

