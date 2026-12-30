# Example file showing a basic pygame "game loop"
import pygame
import entity
import drawnable
import world as _world
import bounce
import pygame
import math
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
world = _world.World(screen.get_size(),gravity=(0,80),friction=0.9)
world.add_entiy(
    entity.Player((0,-200),world,[drawnable.Circle((0,0),"blue",15),
   drawnable.Circle((0,0),"red",2)
    
    ],
    [bounce.Rect((-15,-15),(30,30))],speed=90)
)
world.add_entiy(entity.Entity((0,100),world,[drawnable.Rectangle((0,0),"grey",10000,30)],[bounce.Rect((0,0),(10000,30))],fix=True))
world.camera.add_entity_to_track_list(world.entities[0],"natural")
world.camera.auto_toggle()
world.game_speed = 1
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("aqua")
    world.update()
    world.draw(screen,True)

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    #clock.tick(60)  # limits FPS to 60

pygame.quit()