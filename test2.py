import entity
import drawnable
import world as _world
import bounce
import pygame
import math
def fleche_touche_cible(entity_source:entity.Entity,entity_cible:entity.Entity):
    global world
    if entity_source.tags.count("arrow") == 1 and entity_cible.tags.count("target") == 1:
        entity_source.kill()
        print("toucher")
        world.camera.delete_tracked_entity()
        world.camera.auto_toggle()
        world.camera.move_to((0,0))

    if entity_source.tags.count("arrow") == 1 and entity_cible.tags.count("wall") == 1:
        entity_source.kill()
        print("louper")
        world.camera.delete_tracked_entity()
        world.camera.auto_toggle()
        world.camera.move_to((0,0))
# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
world = _world.World(screen.get_size(),gravity=(0,0.1),friction=0)
#world.camera.zoom = 0.5
world.add_entiy(
    entity.Entity((20,200),world,[drawnable.Circle((0,0),"purple",20),drawnable.Line((0,0),(1,1),"brown")],[],fix=True,tags=["player"])
)
world.add_entiy(
    entity.Entity((700,300),world,[drawnable.Rectangle((-20,0),"red",40,20)],[bounce.Rect((-20,0),(40,20))],fix=True,tags=["target"],kind="target")
)
world.add_entiy(entity.Entity((0,700),world,[drawnable.Rectangle((0,0),"grey",10000,30)],[bounce.Rect((0,0),(10000,300))],fix=True,tags=["wall"]))
direction = 0
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    world.entities[0].drawables[1].end = pygame.Vector2(math.cos(math.radians(direction))*100,
                                                        math.sin(math.radians(direction))*100)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction -= 10

            if event.key == pygame.K_DOWN:
                direction += 10
               
        if event.type == pygame.MOUSEBUTTONDOWN:
            world.add_entiy(
                entity.Entity(world.entities[0].coordinate.copy(),world,[drawnable.Circle((0,0),"green",5)],[bounce.Rect((-5,-5),(10,10))],tags=["arrow"])
            )
            world.entities[-1].vector += pygame.Vector2(math.cos(math.radians(direction))*10,
                                                        math.sin(math.radians(direction))*10)
            world.entities[-1].add_trigger(entity.Trigger(fleche_touche_cible,"collide<&target,#wall>","collide"))
            world.camera.add_entity_to_track_list(world.entities[-1],"natural")
            world.camera.auto_toggle()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("aqua")
    world.update()
    world.draw(screen)
    world.camera.size = pygame.Vector2(screen.get_size())
    
    #world.camera.move((0,1))
    

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()