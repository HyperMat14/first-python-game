import sys

# Character State (Global Variables)
has_sword = False
has_potion = False
potion_knowledge = False
knight_name = ""

def end_game(message):
    print(f"\n--- END OF JOURNEY ---")
    print(message)
    play_again = input("\nDo you want to try again? (y/n): ").lower()
    if play_again == 'y':
        main() # Restart the game
    else:
        print("Thank you for playing!")
        sys.exit()

def kingdom():
    print("\n[DRAGON'S KINGDOM]")
    print("The air is hot and smells of sulfur. The dragon roars at the top of the tower!")
    
    print("1. Fight the dragon")
    if has_potion:
        print("2. Use the magical potion")
        print("3. Flee")
    else:
        print("2. Flee")

    choice = input("> ")
    
    if choice == "1":
        if has_sword:
            end_game(f"With the Village's sword, {knight_name} defeats the dragon and saves the kingdom!")
        else:
            end_game("Without a weapon, the dragon easily defeats you. You became a barbecue.")
    elif choice == "2":
        if has_potion:
            end_game("The potion breaks the spell! The dragon shines and becomes a princess. Love wins!")
        else:
            forest()
    elif choice == "3" and has_potion:
        forest()
    else:
        print("\nThat action is not available right now.")
        kingdom()

def ruins():
    global has_potion
    print("\n[ABANDONED RUINS]")
    if not has_potion:
        print("You find a shiny flask hidden under a statue. You got the POTION!")
        has_potion = True
    else:
        print("The ruins are silent. You've already taken everything that was here.")
    
    input("\nPress Enter to return to the forest...")
    forest()

def village():
    global has_sword, potion_knowledge
    print("\n[VILLAGE OF BLACKSMITHS]")

    while True:
        if not has_sword:
            print("1. Talk to the villagers")
            print("2. Get the magical sword")
            print("3. Return to the forest")
            choice = input("> ")

            if choice == "1":
                potion_knowledge = True
                print("\nVillager: 'You seek the dragon? First get the sword in my forge, then the potion in the ruins.'")
                continue
            elif choice == "2":
                print("\nThe blacksmith recognizes your bravery and gives you a MAGICAL SWORD.")
                has_sword = True
                continue
            elif choice == "3":
                break
            else:
                print("\nThat action is not available right now.")
                continue
        else:
            print("1. Talk to the villagers")
            print("2. Return to the forest")
            choice = input("> ")

            if choice == "1":
                potion_knowledge = True
                print("\nVillager: 'You are prepared. The ruins hold a potion that can free the dragon from cursed form.'")
                continue
            elif choice == "2":
                break
            else:
                print("\nThat action is not available right now.")
                continue

    forest()

def forest():
    print(f"\n[CENTRAL FOREST]")
    print(f"Inventory: {'Sword' if has_sword else 'Empty'} | {'Potion' if has_potion else ''}")
    print("Paths open before you:")
    print("1. Head to the Village")
    if potion_knowledge:
        print("2. Explore the Abandoned Ruins")
        print("3. Face the Dragon's Kingdom")
    else:
        print("2. Face the Dragon's Kingdom")
    
    choice = input("> ")
    
    if choice == "1":
        village()
    elif choice == "2":
        if potion_knowledge:
            ruins()
        else:
            kingdom()
    elif choice == "3":
        if potion_knowledge:
            kingdom()
        else:
            print("Path obstructed. Choose 1 or 2.")
            forest()
    else:
        print("Path obstructed.")
        forest()

def main():
    global has_sword, has_potion, potion_knowledge, knight_name
    # Reset status for a new game
    has_sword = False
    has_potion = False
    potion_knowledge = False
    
    print("==============================")
    print("      THE LEGEND OF THE DRAGON       ")
    print("==============================")
    knight_name = input("What is your knight's name? ")
    print(f"\n{knight_name}, your journey begins in your humble home.")
    print("You decide to go to the forest to fulfill your destiny.")
    forest()

# Inicia o programa
if __name__ == "__main__":
    main()