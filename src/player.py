from .entity import Entity

class Player(Entity):
    def __init__(self, name, role):
        super().__init__(
            name,
            role.health,
            role.attack,
            role.defence
        )

        self.role = role
        self.level = 1
        self.experience = 0