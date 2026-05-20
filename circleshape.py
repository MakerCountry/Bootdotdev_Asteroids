import pygame
import sys

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        Cir_A = pygame.math.Vector2(self.position)
        Cir_B = pygame.math.Vector2(other.position)
        Cir_Dist = Cir_A.distance_to(Cir_B)
        if Cir_Dist <= self.radius + other.radius:
            return True
        else:
            return False
