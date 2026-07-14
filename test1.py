import entity
import drawnable
import world
import bounce
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
world = world.World(screen.get_size(),gravity=(0,0.1),friction=0)

world.camera.zoom = 0.5
world.add_entiy(entity.Entity((70,30),world,[
    #entity.Circle((3,3),"red",20),
    drawnable.Circle((0,0),"blue",15),
    drawnable.Bar((0,-20),"red",lambda x:x.vector.y,10)
    ],
    [bounce.Rect((-15,-15),(30,30))]))

"""world.add_entiy(entity.Entity((110,30),world,[
    #entity.Circle((3,3),"red",20),
    drawnable.Circle((0,0),"green",15),
    drawnable.Bar((0,-20),"red",lambda x:x.vector.y,10)
    ],
    [bounce.Rect((-15,-15),(30,30))],poid=2))"""

"""world.add_entiy(entity.Entity((150,30),world,[
    #entity.Circle((3,3),"red",20),
    drawnable.Circle((0,0),"red",15),
    drawnable.Bar((0,-20),"red",lambda x:x.vector.y,10)
    ],
    [bounce.Rect((-15,-15),(30,30))],poid=3))"""

world.add_entiy(entity.Entity((0,1000),world,[drawnable.Rectangle((0,0),"grey",1000,30)],[bounce.Rect((0,0),(1000,300))],fix=True))
#world.entities[0].add_trigger(entity.Trigger(print,"collide","update test log"))
#world.entities[0].vector.x += 20
#world.entities[0].vector.y -= 50
world.camera.add_entity_to_track_list(world.entities[-2])
world.camera.auto_toggle()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")
    world.update()
    world.draw(screen)
    world.camera.size = pygame.Vector2(screen.get_size())
    
    #world.camera.move((0,1))
    

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()