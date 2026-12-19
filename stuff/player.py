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
        self.velocity_y = 0
        self.gravity = 0.8
        self.jump = -100
        self.on_ground = False


    def update(self):
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move_up()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.move_left()
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move_down()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.move_right()

    def move_up(self):
        if self.on_ground:
            self.velocity_y = self.jump
            self.on_ground = False
    def move_down(self):
        self.rect.y += 1
    def move_left(self):
        self.rect.x -= 1

    def move_right(self):
        self.rect.x += 1

    def draw(self, screen):
        screen.blit(self.image, self.rect)