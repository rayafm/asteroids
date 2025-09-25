# import open-source pygame library
import pygame

# from constants.py into the current file
from constants import *

def main():
    # initialize pygame
    pygame.init()
    
    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")

    # get a new GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Create the game loop
    var = True
    while var:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        pygame.display.flip()


if __name__ == "__main__":
    main()