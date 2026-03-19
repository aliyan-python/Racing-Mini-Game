# Racing Mini Game
# Objective: Create a text-based racing game where the player races against a computer. Each turn moves both racers forward randomly, and the first to reach the finish line wins.

import random


def racing_game():
    player_pos = 0
    computer_pos = 0
    finish_line = 20

    print("Welcome To Racing Game")
    print("First To Reach 20 Steps Will Win\n")

    while player_pos < finish_line and computer_pos < finish_line:
        input("Press Enter to race...")

        player_move = random.randint(1, 3)
        computer_move = random.randint(1, 3)

        player_pos += player_move
        computer_pos += computer_move

        print("You moved:", player_move, "| Total:", player_pos)
        print("Computer Moved:", computer_move, "| Total:", computer_pos)

        print("\nTrack")
        print("You:      " + "-" * player_pos + "Player")
        print("Computer:      " + "-" * computer_pos + "Computer")

    if player_pos >= finish_line and computer_pos >= finish_line:
        print("It's a tie!")
    elif player_pos >= finish_line:
        print("You win the race!")
    else:
        print("Computer wins the race!")


racing_game()
