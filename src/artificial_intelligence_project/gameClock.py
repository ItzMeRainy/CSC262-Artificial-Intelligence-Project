import pygame

class gameClock:
    def __init__(self):
        self.clock: pygame.Clock = pygame.time.Clock()

    def getDeltaTime(self, FPS: int) -> float:
        return self.clock.tick(FPS) / 1000.0