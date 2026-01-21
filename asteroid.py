from circleshape import CircleShape
import constants, pygame
from logger import log_state, log_event
import random


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        random_angle = random.uniform(20, 50)

        new_ast_dir1 = self.velocity.rotate(random_angle)
        new_ast_dir2 = self.velocity.rotate(-random_angle)

        new_ast1 = Asteroid(self.position.x, self.position.y, self.radius - constants.ASTEROID_MIN_RADIUS)
        new_ast2 = Asteroid(self.position.x, self.position.y, self.radius - constants.ASTEROID_MIN_RADIUS)
        new_ast1.velocity = new_ast_dir1 * 1.2
        new_ast2.velocity = new_ast_dir2 * 1.2
