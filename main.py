import random
from src import character_class
from src.player import Player

def main():
    print("Welcome to my text-based adventure game!")

    for key, role in character_class.CLASSES.items():
        print(f"{key}. {role.name}")

    while True:
        try:
            choice = int(input("Choose your class: "))
            chosen_class = character_class.CLASSES.get(choice)

            if chosen_class is None:
                print("Invalid class. Try again.")
            else:
                player = Player("Hero", chosen_class)
                break
        except:
            print("Please enter a number. Try again.")

    print(f"You are a {player.role.name}.")

if __name__ == "__main__":
    main()