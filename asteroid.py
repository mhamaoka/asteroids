import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from constants import PLAYER_SPEED
from constants import PLAYER_TURN_SPEED
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_one.velocity = self.velocity.rotate(random_angle) * 1.2
        asteroid_two = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_two.velocity = self.velocity.rotate(random_angle * -1) * 1.2

    def draw(self, screen: pygame.Surface, color: str, position: list, width: int) -> None:
        rect = pygame.draw.circle(screen, color, position, self.radius, width)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

