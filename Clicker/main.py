import pygame
import sys
from settings import *
from game import Game

def main():
    game = Game()

    background = game.load_image(
        "background.png",
        WIDTH, HEIGHT,
        WIDTH, HEIGHT)
    button = game.load_image(
        "button.png",
        200, 200,
        WIDTH, HEIGHT)

    while game.running:
        game.event_handler(button)

        game.screen.blit(background[0], background[1])
        game.screen.blit(button[0], button[1])

        pygame.display.flip()
        game.clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
        



        