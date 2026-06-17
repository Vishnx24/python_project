import random


CHOICES = ("stone", "paper", "scissor")


def get_computer_choice():
    return random.choice(CHOICES)


def get_user_choice():
    while True:
        choice = input("Choose stone, paper, or scissor: ").strip().lower()
        if choice in CHOICES:
            return choice
        print("Invalid choice. Please enter stone, paper, or scissor.")


def decide_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    if (
        (user_choice == "stone" and computer_choice == "scissor")
        or (user_choice == "paper" and computer_choice == "stone")
        or (user_choice == "scissor" and computer_choice == "paper")
    ):
        return "user"
    return "computer"


def play_game():
    print("Welcome to Stone Paper Scissor!")

    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = decide_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a tie!")
        elif result == "user":
            print("You win!")
        else:
            print("Computer wins!")

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play_game()
