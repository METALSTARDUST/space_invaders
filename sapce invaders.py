import sys
import pygame
from configuraçoes.py import Settings

def run_game():
    pygame.init()
    configuraçoesdoJogo = settings()
    screen = pygame.display.set_mode(
        (configuraçoesdoJogo.screen_width, configuraçoesdoJogo.screen_height))

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        pygame.display.flip()

run_game()
