import pygame as pg
#import drawnable
#import world
import bounce

class Trigger:
   def __init__(self,callable,event_name:str,name:str) -> None:
      self.callable = callable
      self.event_name = event_name
      self.name = name
      

   def run(self, entity, *args):
      self.callable(entity, *args)




class Entity:
   def __init__(self,coordinate,world,drawable:list,bounces:list[bounce.Bounce],poid=1,bounceabilite=0,do_gravity=True,fix=False,tags:list=[],kind=None,id:str=""):
      self.coordinate = pg.Vector2(coordinate)
      self.vector = pg.Vector2()
      self.world = world
      self.drawables = drawable
      self.is_alive = True
      self.triggers = []
      self.triggers:list[Trigger]
      self.do_gravity = do_gravity
      self.fix = fix
      self.poid = poid
      self.in_camera = False
      self.bounces = bounces
      self.bounceabilite = bounceabilite
      self.tags = tags
      self.kind = kind
      self.id = id
      self.last_coordinate = pg.Vector2(coordinate)

   def _draw(self,surface:pg.Surface):
      for drawable in self.drawables:
         drawable._draw(surface,self)

   def _launch_triggers(self, event:str, *args, other_entity=None):
    #print(event)
    
    for trigger in self.triggers:
        
        if trigger.event_name.split("<")[0] == event:
            if len(trigger.event_name.split("<")) == 2 and trigger.event_name.endswith(">") and other_entity != None:
               #print("yes",trigger.event_name)
               if check_if_entity_in_selctor(other_entity,trigger.event_name.split("<")[1].removesuffix(">")):
                  #print("selctor valid",other_entity,trigger)
                  trigger.run(self, *args)
            else:
               #print("no",trigger.event_name)
               trigger.run(self, *args)

   def _colide(self, entities: list["Entity"]):
    touched = []

    for other in entities:
        if other is self:
            continue

        for b1 in self.bounces:
            for b2 in other.bounces:
                if b1.collide([b2]):
                    touched.append(other)
                    break
            else:
                continue
            break

    return (len(touched) > 0, touched)
      
   def _update(self):
      #print(self)
      
      self._launch_triggers("update")
      
      if not self.fix:
         self.coordinate += self.vector

      self.vector -= self.vector * self.world.FRICTION
      if self.do_gravity:
         self.vector += self.world.GRAVITY*self.poid
      for collide in self.bounces:
         collide.update(self.coordinate)
      collides = self._colide(self.world.entities)
      
      if collides[0]:
        
         
         self.coordinate.xy = self.last_coordinate.copy()
         self.coordinate += self.world.GRAVITY*self.poid
         for entity in collides[1]:
            self._launch_triggers("collide",entity,other_entity=entity)

      self.last_coordinate = self.coordinate.copy()
   def add_trigger(self,trigger:Trigger):
      self.triggers.append(trigger)

   def kill(self):
      self.is_alive = False

   def __str__(self) -> str:
      return f"<entity.Entity coordinate : {tuple(self.coordinate)}, vector : {tuple(self.vector)}"




def check_if_entity_in_selctor(entity:Entity,selctor:str):
   parts = (_.strip() for _ in selctor.split(","))
   is_true = False
   for part in parts:
      #print(part)
      if part.startswith("@"):
         if entity.id == part.removeprefix("@"):
            is_true = True
      elif part.startswith("#"):
         if part.removeprefix("#") in entity.tags:
            is_true = True

      elif part.startswith("&"):
         if entity.kind == part.removeprefix("&"):
            is_true = True

   return is_true

