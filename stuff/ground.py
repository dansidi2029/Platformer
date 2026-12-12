import pygame
from Settings import SCREEN_WIDTH, SCREEN_HEIGHT
class Tilemap(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/Codewiz/Documents/Dan Sidi/stuff/Brick_Block.png")
        self.image = pygame.transform.scale(self.image, (SCREEN_WIDTH, 100))
        self.rect = self.image.get_rect()
        self.rect.topleft = (0 ,SCREEN_HEIGHT-100)