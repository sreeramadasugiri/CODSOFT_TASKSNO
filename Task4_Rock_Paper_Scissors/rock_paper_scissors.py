
# CodSoft Task 4 - Rock Paper Scissors Game

import random


# Available game choices
choices = ("rock", "paper", "scissors")


# Function to get user choice
def get_user_choice():

    while True:

        user_choice = input(
            "\nEnter your choice (rock/paper/scissors): "
        ).strip().lower()

        if user_choice in choices:
            return user_choice

        else:
            print("Invalid choice! Please select rock, paper or scissors.")


# Function to generate computer choice
def get_computer_choice():

    return random.choice(choices)


# Function to determine the winner
def determine_winner(user_choice, computer_choice):

    if user_choice == computer_choice:
        return "tie"

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or
        (user_choice == "paper" and computer_choice == "rock")
        or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        return "user"

    else:
        return "computer"


# Function to display the result
def display_result(user_choice, computer_choice, winner):

    print("\n========== ROUND RESULT ==========")

    print("Your choice     :", user_choice)
    print("Computer choice :", computer_choice)

    if winner == "user":
        print("Result          : You won!")

    elif winner == "computer":
        print("Result          : Computer won!")

    else:
        print("Result          : It's a tie!")


# Function to display scoreboard
def display_scoreboard(user_score, computer_score, tie_score):

    print("\n========== SCOREBOARD ==========")

    print("Your Score     :", user_score)
    print("Computer Score :", computer_score)
    print("Tied Rounds    :", tie_score)

    print("================================")


# Function to ask whether the user wants to play again
def play_again():

    while True:

        answer = input(
            "\nDo you want to play again? (y/n): "
        ).strip().lower()

        if answer in ("y", "yes"):
            return True

        elif answer in ("n", "no"):
            return False

        else:
            print("Invalid input! Please enter y or n.")


# Main function
def main():

    user_score = 0
    computer_score = 0
    tie_score = 0

    print("\n===================================")
    print("   ROCK PAPER SCISSORS GAME")
    print("===================================")

    print("\nGame Rules:")
    print("1. Rock beats Scissors")
    print("2. Scissors beats Paper")
    print("3. Paper beats Rock")
    print("4. Same choices result in a Tie")

    while True:

        # Get user and computer choices
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        # Determine winner
        winner = determine_winner(
            user_choice,
            computer_choice
        )

        # Update scores
        if winner == "user":
            user_score += 1

        elif winner == "computer":
            computer_score += 1

        else:
            tie_score += 1

        # Display round result
        display_result(
            user_choice,
            computer_choice,
            winner
        )

        # Display current scoreboard
        display_scoreboard(
            user_score,
            computer_score,
            tie_score
        )

        # Ask user to play another round
        if not play_again():
            break

    # Display final scoreboard
    print("\n========== FINAL RESULT ==========")

    display_scoreboard(
        user_score,
        computer_score,
        tie_score
    )

    if user_score > computer_score:
        print("Congratulations! You are the overall winner.")

    elif computer_score > user_score:
        print("Computer is the overall winner. Better luck next time!")

    else:
        print("The game ended in an overall tie!")

    print("\nThank you for playing Rock Paper Scissors!")


# Program execution starts here
if __name__ == "__main__":
    main()
