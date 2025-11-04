import pygame
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        color = "white"
        WIDTH = 2
        pygame.draw.circle(screen, color, self.position, self.radius, WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
