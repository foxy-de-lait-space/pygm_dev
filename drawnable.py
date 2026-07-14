import pygame as pg
import entity
import bounce


class Drawable:
    
    def __init__(self, coordinate, color):
        self.coordinate = pg.Vector2(coordinate)
        self.color = color

    def get_camera(self, entity):
        return entity.world.camera

    def world_to_screen(self, entity):
        camera = self.get_camera(entity)

        return (self.coordinate + entity.coordinate - camera.coordinate) * camera.zoom

    def scale(self, entity, value):
        return value * self.get_camera(entity).zoom

    def _draw(self, surface: pg.Surface, entity: entity.Entity):
        raise NotImplementedError


class Circle(Drawable):

    def __init__(self, coordinate, color, radius):
        super().__init__(coordinate, color)
        self.radius = radius

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        pos = self.world_to_screen(entity)
        radius = self.scale(entity, self.radius)

        pg.draw.circle(surface, self.color, pos, int(radius))


class Rectangle(Drawable):

    def __init__(self, coordinate, color, width, height):
        super().__init__(coordinate, color)
        self.width = width
        self.height = height

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        pos = self.world_to_screen(entity)

        rect = pg.Rect(
            pos.x,
            pos.y,
            self.scale(entity, self.width),
            self.scale(entity, self.height),
        )

        pg.draw.rect(surface, self.color, rect)


class Line(Drawable):

    def __init__(self, start, end, color, width=1):
        super().__init__(start, color)
        self.end = pg.Vector2(end)
        self.width = width

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        start = self.world_to_screen(entity)

        end = (self.end + entity.coordinate - camera.coordinate) * camera.zoom

        pg.draw.line(
            surface,
            self.color,
            start,
            end,
            max(1, int(self.scale(entity, self.width))),
        )


class Polygon(Drawable):

    def __init__(self, points, color):
        super().__init__((0, 0), color)
        self.points = [pg.Vector2(p) for p in points]

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        points = [
            (p + entity.coordinate - camera.coordinate) * camera.zoom
            for p in self.points
        ]

        pg.draw.polygon(surface, self.color, points)


class Ellipse(Drawable):

    def __init__(self, coordinate, color, width, height):
        super().__init__(coordinate, color)
        self.width = width
        self.height = height

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        pos = self.world_to_screen(entity)

        rect = pg.Rect(
            pos.x,
            pos.y,
            self.scale(entity, self.width),
            self.scale(entity, self.height),
        )

        pg.draw.ellipse(surface, self.color, rect)


class Arc(Drawable):

    def __init__(self, coordinate, color, width, height, start_angle, end_angle, line_width=1):
        super().__init__(coordinate, color)
        self.width = width
        self.height = height
        self.start_angle = start_angle
        self.end_angle = end_angle
        self.line_width = line_width

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        pos = self.world_to_screen(entity)

        rect = pg.Rect(
            pos.x,
            pos.y,
            self.scale(entity, self.width),
            self.scale(entity, self.height),
        )

        pg.draw.arc(
            surface,
            self.color,
            rect,
            self.start_angle,
            self.end_angle,
            max(1, int(self.scale(entity, self.line_width))),
        )


class Text(Drawable):

    def __init__(self, coordinate, color, text, font):
        super().__init__(coordinate, color)
        self.text = text
        self.font = font

    def _draw(self, surface, entity):
        img = self.font.render(self.text, True, self.color)

        pos = self.world_to_screen(entity)
        surface.blit(img, pos)


class Image(Drawable):

    def __init__(self, coordinate, image):
        super().__init__(coordinate, None)
        self.image = image

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        pos = self.world_to_screen(entity)

        img = pg.transform.scale(
            self.image,
            (
                int(self.image.get_width() * camera.zoom),
                int(self.image.get_height() * camera.zoom),
            ),
        )

        surface.blit(img, pos)


class Bar(Drawable):

    def __init__(self, coordinate, color, value_call, max_value, width=50, height=6):
        super().__init__(coordinate, color)
        self.value_call = value_call
        self.max_value = max_value
        self.width = width
        self.height = height

    def _draw(self, surface, entity):
        camera = self.get_camera(entity)

        value = max(0, min(self.value_call(entity), self.max_value))
        ratio = value / self.max_value

        pos = self.world_to_screen(entity)

        width = self.scale(entity, self.width)
        height = self.scale(entity, self.height)

        background = pg.Rect(
            pos.x - width // 2,
            pos.y - height // 2,
            width,
            height,
        )

        pg.draw.rect(surface, "black", background)

        fill = pg.Rect(
            pos.x - width // 2,
            pos.y - height // 2,
            int(width * ratio),
            height,
        )

        pg.draw.rect(surface, self.color, fill)