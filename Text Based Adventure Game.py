import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause(seconds):
    time.sleep(seconds)

def invalid_choice(func):
    print("Invalid choice. Please try again!\n")
    func()

def intro():
    clear_screen()
    print("😎 Welcome to my super fancy fantastic hunt simulation! 😎")
    pause(0.5)
    print("You have been selected to engage in this adventure!\n")
    pause(0.5)
    print("👻 You have stepped foot onto the porch of a really creepy old house. 👻")
    pause(0.5)
    print("🏆 Your main objective is to collect the treasure and successfully escape. 🏆")
    pause(0.5)
    print("💀 There will be choices along the way that can lead you to victory... or death. 💀\n")
    pause(2)
    choice = input("Do you want to 'knock' on the door or 'bust the door down'?\n").lower()
    if choice == 'knock':
        front_door()
    elif choice == 'bust the door down':
        living_room()
    else:
        invalid_choice(intro)

def front_door():
    pause(1)
    print("\nNo one answered your knock.")
    pause(1)
    print("It seems as if no one is home... ")
    pause(1)
    print("You’re still at the front door.")
    pause(1)
    choice = input("\nDo you want to 'knock again' or 'go to the garage'?\n").lower()
    if choice == 'knock again':
        print("\nGame Over! The homeowner came to the door and kidnapped you!")
        game_over()
    elif choice == 'go to the garage':
        garage()
    else:
        invalid_choice(front_door)

def garage():
    pause(1)
    print("\nYou have entered the garage...")
    pause(1)
    print("There’s a shiny car and a door leading to the back of the house.")
    pause(1)
    print("The car is very expensive and the keys are in it!")
    pause(1)
    choice = input("\nDo you 'steal the car' or 'enter the back door'? \n").lower()
    if choice == 'steal the car':
        print("Game Over! The homeowner heard the engine start and beat you with his cane!")
        game_over()
    elif choice == 'enter the back door':
        wash_room()
    else:
        invalid_choice(garage)

def wash_room():
    print("\nYou sneak in through the back door undetected.")
    pause(1)
    print("A dog sleeps nearby, don’t wake it.")
    choice = input("\nDo you 'investigate' the room or 'take a shower'?\n ").lower()
    if choice == 'investigate':
        print("\nYou accidentally stepped on the dog's tail! Game Over.")
        game_over()
    elif choice == 'take a shower':
        wash_room2()
    else:
        
        invalid_choice(wash_room)
             
def wash_room2():
    print("\nYou feel refreshed, but there’s nothing useful here.")
    pause(1)
    print("You’ll need to explore more to find a special key that may come in handy later...")
    pause(1)
    choice = input("\nDo you go to the 'kitchen' or 'living room'?\n").lower()
    if choice == 'kitchen':
        kitchen()
    elif choice == 'living room':
        print("\nGame Over! The homeowner was watching football and caught you!")
        game_over()
    else:
        invalid_choice(wash_room2)

def living_room():
    print("\nYou’ve busted into the living room!\n")
    pause(1)
    choice = input("Do you 'go to kitchen' or 'snoop around'?\n").lower()
    if choice == 'go to kitchen':
        kitchen()
    elif choice == 'snoop around':
        key()
    else:
        invalid_choice(living_room)

def book():
    print("\nAn item is found inside the safe...")
    pause(1)
    print("Inside the safe, you find an old,dusty book,it might contain clues.")
    pause(1)
    choice = input("\nDo you 'read' or 'destroy' the book?\n").lower()
    if choice == 'read':
        book2()
    elif choice == 'destroy':
        key3()
    else:
        invalid_choice(book)

def key():
    print("\nYou found an oddly shaped key.")
    pause(1)
    print("There’s a safe here, but the key doesn’t look like it fits.")
    pause(1)
    choice = input("\nDo you 'attempt to open the safe' or 'keep snooping around'?\n").lower()
    if choice == 'attempt to open the safe':
        book()
    elif choice == 'keep snooping around':
        print("\nGame Over!The owner found you snooping and tortured you to death.")
        game_over()
    else:
        invalid_choice(key)

def book2():
    print("\nThe book reads: 'The real fortune lies where the engines sleep and the dust never rests.'")
    pause(1)
    print("(Hmm... maybe the garage?)")
    pause(1)
    choice = input("\nDo you go to the 'garage' or 'ignore' the clue?\n").lower()
    if choice == 'garage':
        garage()
    elif choice == 'ignore':
        print("\nGame Over!You wasted time ignoring the clue. The homeowner caught you!")
        game_over()
    else:
        invalid_choice(book2)

def key3():
    print("\nYou found a key inside the book case!")
    pause(1)
    print("It has a design that looks like a bar of soap.")
    pause(1)
    choice = input("\nDo you unlock the 'bedroom' or 'bathroom'?\n").lower()
    if choice == 'bedroom':
        print("Game Over! The homeowner was watching TV and caught you!")
        game_over()
    elif choice == 'bathroom':
        brush()
    else:
        invalid_choice(key3)

def brush():
    print("\nIn the bathroom, you see a cup with soaps, toothpaste, and electric toothbrushes.")
    pause(1)
    print("One toothbrush sounds hollow when you tap it.")
    pause(1)
    choice = input("\nDo you 'break it' or 'turn it on'?\n").lower()
    if choice == 'break it':
        gold()
    elif choice == 'turn it on':
        print("\nGame Over!It triggered a loud alarm! The homeowner caught you!")
        game_over()
    else:
        invalid_choice(brush)

def gold():
    print("\nInside the toothbrush, you find hidden gold!")
    pause(1)
    print("Do you take what you have or risk searching for more?")
    pause(1)
    choice = input("\nDo you 'escape' or 'find more'?\n").lower()
    if choice == 'escape':
        win()
    elif choice == 'find more':
        print("\n Game Over!You got greedy. You’re trapped forever in the house.\n")
        game_over()
    else:
        invalid_choice(gold)

def kitchen():
    print("\nYou sneak into the kitchen and find some delicious-looking snacks.")
    pause(1)
    choice = input("\nDo you 'eat the food' or 'snoop around'?\n").lower()
    if choice == 'eat the food':
        print("\nThe food was poisoned! Game Over.")
        game_over()
    elif choice == 'snoop around':
        key2()
    else:
        invalid_choice(kitchen)

def key2():
    print("\nYou found a small key in a drawer...") 
    pause(1)
    print("There’s a safe in the living room—it might fit this time.")
    pause(1)
    choice = input("\nDo you 'attempt to open the safe' or 'keep snooping around'? ").lower()
    if choice == 'attempt to open the safe':
        win()
    elif choice == 'keep snooping around':
        print("\nGame Over!You made too much noise. The owner caught you!\n")
        game_over()
    else:
        invalid_choice(key2)

def win():
    print("\n🥳 Congratulations! You found the treasure and escaped safely! 🥳\n")
    pause(1)
    play_again = input("Would you like to play again? ('yes' or 'no'): ").lower()
    if play_again == 'yes':
        clear_screen()
        intro()
    elif play_again == 'no':
        print("\n😈 Thanks for playing! 😈")
    else:
        invalid_choice(win)

def game_over():
    pause(1)
    print("You have lost 😢")
    pause(1)
    play_again = input("Would you like to play again? ('yes' or 'no'): ").lower()
    if play_again == 'yes':
        clear_screen()
        intro()
    elif play_again == 'no':
        print("\n😈 Thanks for playing! 😈")
    else:
        invalid_choice(game_over)

#Start Game
clear_screen()
intro()