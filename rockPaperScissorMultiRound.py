import random

def rock_paper_scissor_multi_round():
    # List of possible choices
    choices = ["rock", "paper", "scissors"]

    # Scoreboard
    user_score = 0
    computer_score = 0
    ties = 0

    print("Welcome to Rock, Paper, Scissors!")
    print("Type 'quit' to end the game.\n")

    while True:
        # Get user choice
        user_choice = input("Enter rock, paper, or scissors: ").lower()

        if user_choice == "quit":
            print("\nFinal Scores:")
            print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
            print("Thanks for playing! 👋")
            break
        if user_choice not in choices:
            print("Invalid choice! Please try again.\n")
            continue
        # Get computer choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        # Decide the winner
        if user_choice == computer_choice:
            print("It's a tie!\n")
            ties += 1
        elif (user_choice == "rock" and computer_choice == "scissors") or \
                (user_choice == "paper" and computer_choice == "rock") or \
                (user_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!\n")
            user_score += 1
        else:
            print("Computer wins this round!\n")
            computer_score += 1
if __name__ == '__main__':
    rock_paper_scissor_multi_round()