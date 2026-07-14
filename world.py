import pygame as pg
import entity
import camera
class World:
   def __init__(self,camera_size,friction=0.03,gravity=(0,0),):
      self.entities = []
      self.entities:list[entity.Entity]
      self.FRICTION = friction
      self.GRAVITY = pg.Vector2(gravity)
      self.camera = camera.Camera((0,0),self,camera_size)
   def add_entiy(self,entity):
      self.entities.append(entity)
   
   def draw(self,surface:pg.Surface):
      
      for entity in self.camera.get_entity_in_view(self.entities,40):
         #print(entity)
         
         entity._draw(surface)
         
         

   def update(self):
      
      for entity in self.entities:
         entity._update()
         if not entity.is_alive:
            self.entities.remove(entity)
      self.camera.update()