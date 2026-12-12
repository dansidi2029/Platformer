import pygame
from Settings import SCREEN_HEIGHT, SCREEN_WIDTH

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50,50))
        self.image = pygame.image.load("C:/Users/Codewiz/Documents/Dan Sidi/stuff/Mario.png")
        #TODO fix the scaling bug 
        self.image = pygame.transform.scale(self.image, (100, 75))
        self.rect = self.image.get_rect()
        self.rect.center = SCREEN_WIDTH//2, SCREEN_HEIGHT//2

    def move_up(self):
        self.rect.y += 5
        self.image = self.rect
        # TODO: move Player's image after moving the hitbox

    def move_down(self):
        self.rect.y -= 5
        
    def move_left(self):
        self.rect.x -= 5

    def move_right(self):
        self.rect.x += 5
