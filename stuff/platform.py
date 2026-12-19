import pygame
from Settings import SCREEN_WIDTH, SCREEN_HEIGHT
class Platform(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/Codewiz/Documents/Dan Sidi/stuff/Brick_Block.png")
        self.image = pygame.transform.scale(self.image, (200, 50))
        self.rect = self.image.get_rect()
        self.rect.center = SCREEN_WIDTH//2, 210