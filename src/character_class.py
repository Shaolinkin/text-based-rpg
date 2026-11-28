class CharacterClass:
    def __init__(self, name, health, mana, attack, defence):
        self.name = name
        self.health = health
        self.mana = mana
        self.attack = attack
        self.defence = defence

WARRIOR = CharacterClass("Warrior", 100, 10, 15, 20)
MAGE = CharacterClass("Mage", 70, 80, 5, 10)