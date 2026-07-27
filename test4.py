# Example file showing a basic pygame "game loop"
import pygame
import entity
import drawnable
import world as _world
import bounce
import pygame
import math
import random
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
tick = 1

world = _world.World(screen.get_size(),gravity=(0,10),friction=0.1)
world.add_entiy(entity.Entity((0,700),world,[drawnable.Rectangle((0,0),"grey",10000,30)],[bounce.Rect((0,0),(10000,30))],fix=True))
for loop in range(1):
    world.add_entiy(entity.Entity((random.uniform(30,1300),random.uniform(30,1300)),world,[drawnable.Circle((0,0),"purple",5)],[bounce.Rect((5,-5),(10,10))],bounceabilite=0.5))

world.game_speed = 0.1
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("aqua")
    world.update()
    world.draw(screen)

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    #print(world.entities[0])
    pygame.display.flip()
    if tick%2 == 1:
      world.add_entiy(entity.Entity((random.uniform(30,1300),random.uniform(30,1300)),world,[drawnable.Circle((0,0),"purple",5)],[bounce.Rect((5,-5),(10,10))],bounceabilite=1))
    tick += 1
    #clock.tick(60)  # limits FPS to 60

pygame.quit()