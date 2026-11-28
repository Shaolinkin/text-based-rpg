import random
from src import character_class
from src.player import Player

def main():
    print("Welcome to my text-based adventure game!")

    player = Player("Hero", character_class.MAGE)
    print(f"You are a {player.character_class.name}.")
    
if __name__ == "__main__":
    main()
