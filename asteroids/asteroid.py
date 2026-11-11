from constants import *
from circleshape import *
from asteroidfield import *
from logger import *
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position+=self.velocity*dt

    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_radius=self.radius-ASTEROID_MIN_RADIUS
            a1=Asteroid(self.position[0], self.position[1], new_radius)
            a2=Asteroid(self.position[0], self.position[1], new_radius)
            a1.velocity=self.velocity.rotate(random.uniform(20,50))*1.2
            a2.velocity=self.velocity.rotate(-random.uniform(20,50))*1.2


