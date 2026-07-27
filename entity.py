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
   def __init__(self,coordinate,world,drawable:list,bounces:list[bounce.Bounce],poid=1,bounceabilite:float=0,do_gravity=True,block=True,fix=False,do_collision=True,tags:list=[],kind=None,id:str=""):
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
      self.do_collision = do_collision
      self.block = block

   def _draw(self,surface:pg.Surface,debug=False):
      if debug:
         for bounce in self.bounces :
            bounce._debug_draw()._draw(surface,self) # type: ignore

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

   def _colide(self, entities: list["Entity"],collide_with_non_block_entity=False):
    touched = []

    for other in entities:
        if other is self:
            continue

        for b1 in self.bounces:
            for b2 in other.bounces:
                if b1.collide([b2]):
                  if not collide_with_non_block_entity:
                     if  other.block:
                        touched.append(other)
                        break
                  else:
                     touched.append(other)
                     break

            else:
                continue
            break
    
    
    return (len(touched) > 0, touched)
   def update(self,dt):
      self._update(dt)
   def bounce(self, e2):
    m1 = self.poid
    m2 = e2.poid

    # normale de collision
    n = e2.coordinate - self.coordinate

    if n.length_squared() == 0:
        return

    n = n.normalize()

    # vitesse relative
    rv = self.vector - e2.vector

    # vitesse selon la normale
    vel_normal = rv.dot(n)

    # ils s'éloignent déjà
    if vel_normal > 0:
        return

    restitution = min(self.bounceabilite, e2.bounceabilite)

    j = -(1 + restitution) * vel_normal
    j /= (1 / m1) + (1 / m2)

    impulse = j * n

    self.vector += impulse / m1
    e2.vector -= impulse / m2
   def _update(self, dt):
    self._launch_triggers("update")

    # Gravité
    if self.do_gravity:
        self.vector += self.world.GRAVITY * self.poid * dt

    # Friction
    self.vector *= max(0, 1 - self.world.FRICTION * dt)
    
    # --------------------
    # Déplacement X
    # --------------------
    if not self.fix:
        self.coordinate.x += self.vector.x * dt

    for bounce in self.bounces:
        bounce.update(self.coordinate)

    collides = self._colide(self.world.entities)

    if collides[0] and self.do_collision:
        if not self.fix:
         self.coordinate.x -= self.vector.x * dt

        if self.bounceabilite:
            self.vector.x = -self.vector.x * self.bounceabilite
        else:
            self.vector.x = 0

        for bounce in self.bounces:
            
            bounce.update(self.coordinate)

        for entity in collides[1]:
            self.bounce(entity)
            self._launch_triggers(
                "collide",
                entity,
                other_entity=entity
            )

    # --------------------
    # Déplacement Y
    # --------------------
    if not self.fix:
        self.coordinate.y += self.vector.y * dt

    for bounce in self.bounces:
        bounce.update(self.coordinate)

    collides = self._colide(self.world.entities)

    if collides[0] and self.do_collision:
        if not self.fix:
         self.coordinate.y -= self.vector.y * dt

        if self.bounceabilite:
            self.vector.y = -self.vector.y * self.bounceabilite
        else:
            self.vector.y = 0

        for bounce in self.bounces:
            bounce.update(self.coordinate)

        for entity in collides[1]:
            self.bounce(entity)
            self._launch_triggers(
                "collide",
                entity,
                other_entity=entity
            )

    if not self.do_collision:
        for bounce in self.bounces:
            
            bounce.update(self.coordinate)
    self._launch_triggers("update")

    # Physique
    self.vector -= (self.vector * self.world.FRICTION)* dt

    

    
        

    # -------------------
    # Déplacement sur X
    # -------------------
    if not self.fix:
      self.coordinate.x += self.vector.x* dt

    for bounce in self.bounces:
        bounce.update(self.coordinate)

    collides = self._colide(self.world.entities)

    if collides[0] and self.do_collision:
        #print(collides)
        # On revient en arrière uniquement sur X
        self.coordinate.x -= self.vector.x* dt
        if self.bounceabilite != 0:
         self.vector.x = (-self.vector.x * self.bounceabilite)* dt
        else:
           self.vector.x *= 0

        for bounce in self.bounces:
            bounce.update(self.coordinate)

        for entity in collides[1]:
            self._launch_triggers("collide", entity, other_entity=entity)

    # -------------------
    # Déplacement sur Y
    # -------------------
    if not self.fix:
      self.coordinate.y += (self.vector.y)* dt

    for bounce in self.bounces:
        bounce.update(self.coordinate)

    collides = self._colide(self.world.entities)
    
    if collides[0] and self.do_collision:
        #print(collides)
        # On revient en arrière uniquement sur Y
        self.coordinate.y -= self.vector.y* dt
        if self.bounceabilite != 0:
         self.vector.y = (-self.vector.y * self.bounceabilite)* dt
        else:
           self.vector.y *= 0

        for bounce in self.bounces:
            bounce.update(self.coordinate)

        for entity in collides[1]:
            self._launch_triggers("collide", entity, other_entity=entity)  
    if not self.do_collision:
       #print(collides)
       for bounce in self.bounces:
            bounce.update(self.coordinate)
    if self.do_gravity:
        self.vector += self.world.GRAVITY * self.poid 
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


class Player(Entity):
    def __init__(
        self,
        coordinate,
        world,
        drawable,
        bounces,
        poid=1,
        bounceabilite:float=0,
        do_gravity=True,
        fix=False,
        tags=None,
        kind=None,
        id="",
        keys_assign=None,
        speed=30,
        jump_speed=40
    ):
        if tags is None:
            tags = []

        if keys_assign is None:
            keys_assign = {
                "up": pg.K_UP,
                "down": pg.K_DOWN,
                "left": pg.K_LEFT,
                "right": pg.K_RIGHT,
                "jump": pg.K_SPACE,
            }

        super().__init__(
            coordinate,
            world,
            drawable,
            bounces,
            poid,
            bounceabilite,
            do_gravity,
            
            do_collision=True,
            block=True,
            fix=fix,
            tags=tags,
            kind="player",
            id=id,
        )

        self.key_assign = keys_assign
        self.speed = speed
        self.jump_speed = jump_speed

    def update(self, dt):
      keys = self.world.keys

      direction = 0

      if keys[self.key_assign["left"]]:
         direction -= 1

      if keys[self.key_assign["right"]]:
         direction += 1

      # Accélération
      self.vector.x += direction * self.speed * dt

      # Limite de vitesse
      MAX_SPEED = 350

      self.vector.x = max(
         -MAX_SPEED,
         min(MAX_SPEED, self.vector.x)
      )

      # Saut
      if keys[self.key_assign["jump"]]:
         self.vector.y = -self.jump_speed

      super()._update(dt)

         