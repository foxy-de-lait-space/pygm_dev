import pygame as pg
import bounce
import event

#import accel
from accel import accel

class Entity:

    def __init__(
        self,
        coordinate,
        world,
        drawable: list,
        bounces: list[bounce.Bounce],
        poid=1,
        bounceabilite=0.0,
        do_gravity=True,
        block=True,
        fix=False,
        do_collision=True,
        tags=None,
        kind=None,
        id=""
    ):

        self.coordinate = pg.Vector2(coordinate)
        self.last_coordinate = self.coordinate.copy()

        self.vector = pg.Vector2()

        self.world = world

        self.drawables = drawable
        self.bounces = bounces

        self.poid = poid
        self.bounceabilite = bounceabilite

        self.do_gravity = do_gravity
        self.do_collision = do_collision

        self.block = block
        self.fix = fix

        self.tags = tags if tags else []
        self.kind = kind
        self.id = id

        self.triggers = []

        self.is_alive = True


    # ------------------
    # Rendu
    # ------------------
    @accel(parallelize=False)
    def _draw(self, surface, debug=False):

        if debug:
            for b in self.bounces:
                debug_draw = b._debug_draw()
                if debug_draw:
                    debug_draw._draw(surface, self)

        for drawable in self.drawables:
            drawable._draw(surface, self)



    # ------------------
    # Collision
    # ------------------
    @accel()
    def _colide(self, entities, include_non_block=False):

        touched = []

        for other in entities:

            if other is self:
                continue

            for b1 in self.bounces:
                for b2 in other.bounces:

                    if b1.collide([b2]):

                        if include_non_block or other.block:
                            touched.append(other)

                        break

        return len(touched) > 0, touched



    # ------------------
    # Rebonds
    # ------------------

    def bounce(self, other):

        n = other.coordinate - self.coordinate

        if n.length_squared() == 0:
            return

        n = n.normalize()

        relative_velocity = self.vector - other.vector

        speed = relative_velocity.dot(n)

        if speed > 0:
            return


        restitution = min(
            self.bounceabilite,
            other.bounceabilite
        )


        impulse = -(1 + restitution) * speed

        total_mass = (
            1 / self.poid +
            1 / other.poid
        )

        impulse /= total_mass


        force = impulse * n


        self.vector += force / self.poid
        other.vector -= force / other.poid



    # ------------------
    # Triggers
    # ------------------

    def add_trigger(self, trigger):
        self.triggers.append(trigger)


    def _launch_triggers(self, event, *args, other_entity=None):

        for trigger in self.triggers:

            name = trigger.event_name

            if name.split("<")[0] != event:
                continue


            if "<" in name and other_entity:

                selector = (
                    name
                    .split("<")[1]
                    .replace(">", "")
                )

                if event.check_if_entity_in_selector(
                    other_entity,
                    selector
                ):
                    trigger.run(self,*args)

            else:
                trigger.run(self,*args)



    # ------------------
    # Physique
    # ------------------

    def update(self, dt):
        self._update(dt)


    @accel()
    def _update(self, dt):
        for bounce in self.bounces:
            bounce.update(self.coordinate)
        self._launch_triggers("update")


        # gravité

        if self.do_gravity:
            self.vector += (
                self.world.GRAVITY
                * self.poid
                * dt
            )


        # friction

        self.vector *= max(
            0,
            1 - self.world.FRICTION * dt
        )


        # déplacement horizontal

        self.move_x(
            self.vector.x * dt
        )


        # déplacement vertical

        self.move_y(
            self.vector.y * dt
        )


    @accel()
    def move_x(self, amount):

        if self.fix:
            return


        self.coordinate.x += amount

        self.update_bounces()


        hit = self._colide(
            self.world.entities
        )


        if hit[0] and self.do_collision:

            self.coordinate.x -= amount

            self.update_bounces()


            self.vector.x = (
                -self.vector.x
                * self.bounceabilite
                if self.bounceabilite
                else 0
            )*0


            for e in hit[1]:
                self.bounce(e)

                self._launch_triggers(
                    "collide",
                    e,
                    other_entity=e
                )
    @accel()
    def move_y(self, amount):

        if self.fix:
            return


        self.coordinate.y += amount

        self.update_bounces()


        hit = self._colide(
            self.world.entities
        )


        if hit[0] and self.do_collision:

            self.coordinate.y -= amount

            self.update_bounces()


            self.vector.y = (
                -self.vector.y
                * self.bounceabilite
                if self.bounceabilite
                else 0
            )


            for e in hit[1]:

                self.bounce(e)

                self._launch_triggers(
                    "collide",
                    e,
                    other_entity=e
                )


    @accel()
    def update_bounces(self):

        for b in self.bounces:
            b.update(self.coordinate)



    def kill(self):
        self.is_alive = False



    def __str__(self):
        return (
            f"<Entity pos={tuple(self.coordinate)} "
            f"vel={tuple(self.vector)}>"
        )


class Player(Entity):

    def __init__(
        self,
        coordinate,
        world,
        drawable,
        bounces,
        poid=1,
        bounceabilite=0,
        do_gravity=True,
        fix=False,
        tags=None,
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
            poid=poid,
            bounceabilite=bounceabilite,
            do_gravity=do_gravity,
            block=True,
            fix=fix,
            do_collision=True,
            tags=tags,
            kind="player",
            id=id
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


        # accélération horizontale
        self.vector.x += (
            direction
            * self.speed
            * dt
        )


        # limite vitesse
        MAX_SPEED = 350

        self.vector.x = max(
            -MAX_SPEED,
            min(MAX_SPEED, self.vector.x)
        )


        # saut
        if keys[self.key_assign["jump"]]:

            # évite le vol infini
            # (à améliorer avec un booléen grounded)
            self.vector.y = -self.jump_speed


        super()._update(dt)