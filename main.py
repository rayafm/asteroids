# import open-source pygame library
import pygame

# from constants.py into the current file
from constants import *
from player import Player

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

    # create Groups
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()

    # instantiate a Player object
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player_p = Player(x, y)

    while var:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        # call the update method
        updatables.update(dt)
        
        # re-render the player on the screen each frame
        for drawable in drawables:
            drawable.draw(screen)

        pygame.display.flip() 
    
    clock.tick(60)
    dt = clock.tick(60) / 1000 # convert milliseconds to seconds 

    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")

    Player.containers = (updatables, drawables)
    
if __name__ == "__main__":
    main()