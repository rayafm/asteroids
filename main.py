# import open-source pygame library
import pygame

# from constants.py into the current file
from constants import *

def main():
    # initialize pygame
    pygame.init()

    # get a new GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    # create a clock object
    clock = pygame.time.Clock()

    # delta time
    dt = 0
    
    # create the game loop
    var = True
    while var:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        pygame.display.flip() 
    
    clock.tick(60)
    dt = clock.tick(60) / 1000 # convert milliseconds to seconds 

    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()