from circleshape import CircleShape
import pygame
import constants    

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        for container in self.containers:
            container.add(self)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (round(self.position.x), round(self.position.y)), self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        