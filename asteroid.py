from circleshape import CircleShape
from constants import WHITE, LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
import random
from logger import log_state, log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, WHITE, self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            spawn_asteroid_vector_1 = self.velocity.rotate(random_angle)
            spawn_asteroid_vector_2 = self.velocity.rotate(-random_angle)
            spawn_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_1 = Asteroid(self.position.x, self.position.y, spawn_asteroid_radius)
            asteroid_2 = Asteroid(self.position.x, self.position.y, spawn_asteroid_radius)
            asteroid_1.velocity = spawn_asteroid_vector_1 * 1.2
            asteroid_2.velocity = spawn_asteroid_vector_2 * 1.2
