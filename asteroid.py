
import random
from logger import log_event
from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, LINE_WIDTH)
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_radius = random.uniform(20,50)
        a1_radius = self.velocity.rotate(new_radius)
        a2_radius = self.velocity.rotate(-new_radius)
        a1 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        a1.velocity = a1_radius * 1.2
        a2 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        a2.velocity = a2_radius * 1.2
        a1.add(*Asteroid.containers)
        a2.add(*Asteroid.containers)