# def nameRecicnZER():
#     if NAME == "Sean":
#         print("hello to young to be 37")


import pygame
from stuff.player import Player
import Settings
import random
from stuff.ground import Tilemap
pygame.init()

screen_dimeninstions= Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT
screen = pygame.display.set_mode(screen_dimeninstions)
pygame.display.set_caption("stuff")
# make a group of sprites so they aren't random and scattered
all_sprites = pygame.sprite.Group()
Dude = Player()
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

clock = pygame.time.Clock()

all_sprites.add(Dude, clouds, ground)
running = True
while running:
    # check for user input events (keyboard, mouse, controller keys pressed)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.K_w:
            Dude.move_up()
        if event.type == pygame.K_a:
            Dude.move_left
        if event.type == pygame.K_s:
            Dude.move_down
        if event.type == pygame.K_d:
            Dude.move_right
    # fill the screen window with a green color
    screen.fill((173,216,230))
    #Dude.update()

    all_sprites.draw(screen)
    # update the screen image
    pygame.display.flip()
    # update the game clock (60 fps)
    clock.tick(60)

# safelty close and quit the game window
pygame.quit()
