from .entity import Entity

class Enemy(Entity):
    def __init__(self, name, health, attack, defence):
        super().__init__(name, health, attack, defence)