import pygame as pg
import drawnable

class Bounce:
    def __init__(self, coordinate):
        self.coordinate = pg.Vector2(coordinate)
        self.real_coordinate = self.coordinate.copy()
    def collide(self, others: list["Bounce"]):
        hits = []
        for o in others:
            if o is self:
                continue
            if self._collide_one(o):
                hits.append(o)
        return hits

    def _collide_one(self, other: "Bounce") -> bool:
        raise NotImplementedError()
    
    def update(self,coordinate):
        self.real_coordinate = self.coordinate+pg.Vector2(coordinate)
        self._update()

    def _update(self):
        pass 

    def _debug_draw(self) -> None|drawnable.Drawable:
        return None

    def __str__(self) -> str:
        return f"<bounce coordinate : {self.coordinate}>"
    

class Rect(Bounce):
    def __init__(self, coordinate, size):
        super().__init__(coordinate)
        self.size = pg.Vector2(size)
        self.rect = pg.Rect(self.real_coordinate, self.size)

    def _update(self):

        self.rect.topleft = int(self.real_coordinate.x),int(self.real_coordinate.y)
        self.rect.size = int(self.size.x),int(self.size.y)

    def _collide_one(self, other: Bounce) -> bool:
        if isinstance(other, Rect):
            return self.rect.colliderect(other.rect)

        # fallback point collision
        print("unknow bounce")
        return self.rect.collidepoint(other.real_coordinate)
    def _debug_draw(self):
        return drawnable.Rectangle((0,0),(0,139,139),self.rect.width,self.rect.height) 
    def __str__(self) -> str:
        return f"<bounce coordinate : {self.coordinate} size : {self.size}>"