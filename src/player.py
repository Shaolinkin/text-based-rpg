from .entity import Entity

class Player(Entity):
    def __init__(self, name, character_class):
        super().__init__(
            name,
            character_class.health,
            character_class.attack,
            character_class.defence
        )

        self.character_class = character_class
        self.level = 1
        self.experience = 0