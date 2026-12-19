# def nameRecicnZER():
#     if NAME == "Sean":
#         print("hello to young to be 37")


import pygame
from stuff.player import Player
import Settings
import random
from stuff.ground import Tilemap
from stuff.platform import Platform
pygame.init()

screen_dimeninstions= Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT
screen = pygame.display.set_mode(screen_dimeninstions)
pygame.display.set_caption("stuff")
# make a group of sprites so they aren't random and scattered
all_sprites = pygame.sprite.Group()
Dude = Player()

platforms = pygame.sprite.Group()
platforms.add(Platform())

clouds = pygame.sprite.Group()
cloudImage = pygame.image.load("C:/Users/Codewiz/Documents/Dan Sidi/stuff/cloud.png")
class Cloud(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.transform.scale(cloudImage, (100, 75))
        self.rect = self.image.get_rect()
        self.rect.center = x, y
for i in range(10):
    x = random.randint(0, 800)
    y = 50
    clouds.add(Cloud(x, y))
ground = pygame.sprite.Group()
ground.add(Tilemap())
platforms.add(ground)
clock = pygame.time.Clock()

all_sprites.add(clouds, ground, platforms)
running = True
while running:
    # check for user input events (keyboard, mouse, controller keys pressed)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    touch_grass = pygame.sprite.spritecollide(Dude, platforms, False)
    if touch_grass and Dude.velocity_y>0:
        Dude.rect.bottom = touch_grass[0].rect.top
        Dude.velocity_y = 0
        Dude.on_ground = True
    # fill the screen window with a green color
    screen.fill((173,216,230))
    Dude.update()

    all_sprites.draw(screen)
    Dude.draw(screen)
    # update the screen image
    pygame.display.flip()
    #pygame.display.update()
    # update the game clock (60 fps)
    clock.tick(60)

# safelty close and quit the game window
pygame.quit()
