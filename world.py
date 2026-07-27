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
      self.keys = []
      
      self.fps = pg.time.Clock()
      self.nb_entities_rendered = 0
      self.dt = 0
      self.game_speed = 1
      
      self.dt = 0 
      self.fps_history = []

   def get_dt(self):
      return self.fps.tick() / 1000 * self.game_speed
   def add_entiy(self,entity):
      self.entities.append(entity)
   
   def draw(self,surface:pg.Surface,debug=False):
      if debug:
         for x,fps in enumerate(self.fps_history):
            pg.draw.circle(surface,"red",pg.Vector2(x,(-fps)+(surface.get_height()*0.5)),3)
      view = self.camera.get_entity_in_view(self.entities,40)
      for entity in view:
         #print(entity)
         
         entity._draw(surface,debug)
      self.nb_entities_rendered = len(view)
      self.fps_history.append(self.fps.get_fps())
      self.fps_history = self.fps_history[-1000:]

         
         

   def update(self):
      
      self.keys = pg.key.get_pressed()
      dt = self.get_dt()
      for entity in self.entities:
         entity.update(dt)
         if not entity.is_alive:
            self.entities.remove(entity)
      self.camera.update(dt)
      print(self)

   def __str__(self) -> str:
      return f"<World fps:{self.fps.get_fps()} {len(self.entities)} entities updated {self.nb_entities_rendered} entities rendered"