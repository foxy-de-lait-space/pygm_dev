import pygame as pg
import entity
import camera
class World:
   def __init__(self,camera_size,friction=0.03,gravity=(0,0),max_update_distance=10000):
      self.entities = []
      self.entities:list[entity.Entity]
      self.FRICTION = friction
      self.GRAVITY = pg.Vector2(gravity)
      self.camera = camera.Camera((0,0),self,camera_size)
      self.keys = []
      
      self.fps = pg.time.Clock()
      self.nb_entities_rendered = 0
      self.dt = 0
      self.game_speed = 1.0
      
      self.dt = 0 
      self.fps_history = [2.0]
      self.nb_entities_rendered_history = []
      self.nb_entities_updated_history = []
      self.max_update_distance = max_update_distance
      self.nb_entities_updated = 0

   def get_dt(self):
      return self.fps.tick(0) / 1000 * self.game_speed
   def add_entiy(self,entity):
      self.entities.append(entity)
      return entity
   
   def draw(self,surface:pg.Surface,debug=False):
      if debug:
         
         for x,fps in enumerate(self.fps_history):
            pg.draw.circle(surface,"red",pg.Vector2(x,(-fps)+(surface.get_height()*0.5)),1)

         for x,nb_updated in enumerate(self.nb_entities_updated_history):
            pg.draw.circle(surface,"blue",pg.Vector2(x,(-nb_updated)+(surface.get_height()*0.5)),1)

         for x,nb_rendered in enumerate(self.nb_entities_rendered_history):
            pg.draw.circle(surface,"green",pg.Vector2(x,(-nb_rendered)+(surface.get_height()*0.5)),1)

         
         
      view = self.camera.get_entity_in_view(self.entities,40)
      for entity in view:
         #print(entity)
         
         entity._draw(surface,debug)
      self.nb_entities_rendered = len(view)
      self.fps_history.append(self.fps.get_fps())
      self.fps_history = self.fps_history[-1000:]
      self.nb_entities_rendered_history.append(self.nb_entities_rendered)
      self.nb_entities_rendered_history = self.nb_entities_rendered_history[-1000:]

         
         

   def update(self):
      self.nb_entities_updated = 0
      self.keys = pg.key.get_pressed()
      dt = self.get_dt()
      view_center = (self.camera.bounces[0].coordinate)+(self.camera.bounces[0].size/2) # type: ignore
      for entity in self.entities:
         if entity.coordinate.distance_to(view_center) <= self.max_update_distance:
            self.nb_entities_updated += 1
            entity.update(dt)
            if not entity.is_alive:
               self.entities.remove(entity)
      self.camera.update(dt)
      print(self)
      self.nb_entities_updated_history.append(self.nb_entities_updated)
      self.nb_entities_updated_history = self.nb_entities_updated_history[-1000:]

   def __repr__(self) -> str:
      return f"<World fps:{self.fps.get_fps()} moy fps:{sum(self.fps_history)/len(self.fps_history)} {self.nb_entities_updated} entities updated {self.nb_entities_rendered} entities rendered>"