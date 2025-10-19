import pygame
from circleshape import CircleShape
from constants import * 

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        
        self.rotation = 0

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c] 

    # draw the player
    def draw(self, screen):
        color = "white"
        LINE_WIDTH = 2
        pygame.draw.polygon(screen, color, self.triangle(), LINE_WIDTH)

    def rotate(dt):
        self.rotation += PLAYER_TURN_SPEED * dt
        return self.rotation
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            # go left
            self.rotate(-dt)
        if keys[pygame.K_d]:
            # go right
            self.rotate(dt)