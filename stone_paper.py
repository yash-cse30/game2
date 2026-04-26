# Stone Paper Scissors Game in Python
import random
def take_computer_choice():
    return random.randint(1, 3)
def show_choice(choice):
    if choice == 1:
        return "stone"
    if choice == 2:
        return "paper"
    if choice == 3:
        return "scissor"
def winner(user,computer):
    if user==computer:
        return "it is a draw"
    elif(user==1 and computer==3)or\
        (user==2 and computer==1)or\
        (user==3 and computer==2):
        return "you win"
    else:
        return "computer win"
def play_game():
    print("1.stone")
    print("2.paper")
    print("3.scissor")

    user = int (input("enter your choice"))
    computer = take_computer_choice()

    print("you chose:",show_choice(user))
    print("computer choice",show_choice(computer))
    print(winner(user,computer))
play_game()

