class Event_name:
    def __init__(self) -> None:
        pass
    def __str__(self) -> str:
        return ""
    
class Event_selector(Event_name):
    def __init__(self,ids:list[str]=[],tags:list[str]=[],kinds:list[str]=[]) -> None:
        super().__init__()
        self.ids =ids
        self.tags = tags
        self.kinds = kinds
class Event:
    def __init__(self, callable, event_name: str|Event_name, name: str):
        self.callable = callable
        self.event_name = str(event_name)
        self.name = name

    def run(self, entity, *args):
        self.callable(entity, *args)



def check_if_entity_in_selector(entity, selector,mininum_check=1):
    nb_check = 0
    for part in selector.split(","):

        part = part.strip()

        if part.startswith("@"):
            if entity.id == part[1:]:
                nb_check += 1

        elif part.startswith("#"):
            if part[1:] in entity.tags:
                nb_check += 1

        elif part.startswith("&"):
            if entity.kind == part[1:]:
                nb_check += 1
        
        elif part.startswith("°"):
            mininum_check = int(part[1:])
    if nb_check >= mininum_check:
        return True
    else:
        return False

UPDATE = "update"
