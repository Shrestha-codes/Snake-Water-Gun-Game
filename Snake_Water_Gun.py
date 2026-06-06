import random


print("WELCOME TO SNAKE-WATER-GUN GAME")
print("Choose 0 for: SNAKE\nChoose 1 for: WATER\nChoose 2 for: GUN")
moves = {0:'Snake',1:'Water',2:'Gun'}
user_choice = int(input("Select your move:"))
print(f"You have chosen {moves[user_choice]}")
if (user_choice == 0 or user_choice == 1 or user_choice ==2):
    computer_choice = random.choice(list(moves.keys()))
    print(f"Computer has chosen {moves[computer_choice]}") 
    if (user_choice != computer_choice):
        if (user_choice == 0 and computer_choice == 1) or (user_choice == 1 and computer_choice == 2) or (user_choice == 2 and computer_choice == 0):
            print("It's a Win!!")
        else :
            print("You have lost the game!!\nBETTER LUCK NEXT TIME")
    else :
        print("It's a Draw!!")
else :
    print("Wrong Input")