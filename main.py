import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import *
from shot import Shot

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
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # set static containers field of Asteroid class
    Asteroid.containers = (asteroids, updatables, drawables)

    # set static containers field of AsteroidField class
    AsteroidField.containers = updatables

    # instantiate an AsteroidField object
    asteroid_field = AsteroidField()

    # set static containers field of Player class
    Player.containers = (updatables, drawables)

    # instantiate a Player object
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player_p = Player(x, y)

    # set static containers field of Shot class
    Shot.containers = (shots, updatables, drawables)

    while var:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        # call the update method
        updatables.update(dt)

        # print("Shots:", len(shots))

        # check if any asteroid collides with the player
        for asteroid in asteroids:
            if player_p.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
            for shot in shots:
                # check if the shot collides with the asteroid
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")

                    # remove the object
                    shot.kill()

                    # split the object
                    asteroid.split()


        # re-render the player on the screen each frame
        for drawable in drawables:
            drawable.draw(screen)

        pygame.display.flip() 

        dt = clock.tick(60) / 1000 # convert milliseconds to seconds 

    print("Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()