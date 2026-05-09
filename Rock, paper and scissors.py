import random
while True:
    user_action=input("Enter a choice(rock , paper , scissors):")
    possible_actions=["rock","paper","scissors"]
    computer_actions=random.choice(possible_actions)
    print(f"\n You chose {user_action}, computer chose {computer_actions}.\n")


    if user_action == computer_actions:
        print(f"Both players got selected{user_action}. It is a tie!")
    elif user_action=="rock":
        if computer_actions=="scissors":
            print("rock smashes scissors. You win!")
        else:
            print("paper covers rock. You lose!")
    elif user_action=="paper":
        if computer_actions=="rock":
            print("Paper covers rock.You win!")
        else:
            print("Scissors cuts paper. You lose!")
    elif user_action=="scissors":
        if computer_actions=="paper":
            print("Scissors cuts paper. You win!")
        else:
            print("Rock smashes scissors.You lose!")
    play_again =input("play_again?(Y/N):")
    if play_again !="y":
        break

