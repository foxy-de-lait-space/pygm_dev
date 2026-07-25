import pygame as pg
from typing import Literal
import entity
import drawnable

class Camera(entity.Entity):
   def __init__(self, coordinate, world,size:tuple[int,int]):
      super().__init__(coordinate, world,[drawnable.Circle((100,100),"gold",4)],[],do_gravity=False,)
      self.size = pg.Vector2(size)
      self.track_list = []
      self.track_list:list[tuple[pg.Vector2,str,pg.Vector2,int]]
      self.zoom = 1.0
      self.camera_mode = "fix"
      self.camera_mode:Literal["auto","fix"]
      
      
      

   def move(self,coordinate):
      self.coordinate += (coordinate)
      self.camera_mode = "fix"

   def move_to(self,coordinate):
      self.coordinate = pg.Vector2(coordinate)
      self.camera_mode = "fix"
   def update(self):
      if self.camera_mode == "auto":
         if self.track_list[-1][1] == "perfect":
            self.coordinate = (self.track_list[-1][0]-(self.track_list[-1][2]/self.zoom))


         elif self.track_list[-1][1] == "natural":
            self.vector += (((self.track_list[-1][0] - self.track_list[-1][2] ) - self.coordinate)/ self.zoom)
            self.vector /= 9
            #self.vector.x = self.vector.x*-1
            
           
            

      
      
      super()._update()

   def delete_tracked_entity(self):
      self.track_list.pop(-1)

   def add_entity_to_track_list(self,entity:entity.Entity,camera_mode:str="perfect",zoom_margin:int=20):
      self.coordinate = entity.coordinate-pg.Vector2(self.size)/2
      self.track_list.append((entity.coordinate,camera_mode,pg.Vector2(self.size)/2,zoom_margin))

   def auto_toggle(self):
      if self.camera_mode=="fix":
         self.camera_mode = "auto"
         self.fix = False
      else:
         self.camera_mode = "fix"
         self.fix = True
         self.vector = pg.Vector2()


   
         

   def get_entity_in_view(self,entities:list[entity.Entity],margin=10) -> list[entity.Entity]:
      self.view = pg.Rect((self.coordinate-pg.Vector2(margin,margin)),(self.size+pg.Vector2(margin,margin))/self.zoom)
      out = []
      for entity in entities:
         if self.view.collidepoint( entity.coordinate):
            out.append(entity)
      return out


