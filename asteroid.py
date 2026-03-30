import pygame
import random
from circleshape import *
from constants import *
from logger import log_event

pygame.init()
pygame.mixer.init()

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            kill_sound = pygame.mixer.Sound("justsomesounds-click-sound-432501.wav")
            kill_sound.play()
            return "this was a small asteroid"
        log_event("asteroid_split")

        split_sound = pygame.mixer.Sound("dragon-studio-pop-402323.wav")
        split_sound.play()

        new_angle = random.uniform(20, 50)
        new_vector1 = self.velocity.rotate(new_angle)
        new_vector2 = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid1.velocity = new_vector1 * 1.2
        asteroid2.velocity = new_vector2 * 1.2