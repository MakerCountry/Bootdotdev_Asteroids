import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angel = random.uniform(20,50)
            ast_new_1 = self.velocity.rotate(new_angel)
            ast_new_2 = self.velocity.rotate(-1 * new_angel)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            start_ast_loc_1 = Asteroid(self.position[0],self.position[1],new_radius)
            start_ast_loc_2 = Asteroid(self.position[0],self.position[1],new_radius)
            ast_1_vector = ast_new_1 * 1.2
            ast_2_vector = ast_new_2 * 1.2
            start_ast_loc_1.velocity = ast_1_vector
            start_ast_loc_2.velocity = ast_2_vector

