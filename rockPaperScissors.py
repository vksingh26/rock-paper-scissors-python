import random

def rock_paper_scissors():
    #list of possible choices
    choices = ['rock', 'paper', 'scissor']
    #get user choice
    user_choice = input('Please enter rock, paper, or scissor: ').lower()
    #get computer choice
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # Decide the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == 'scissor' and computer_choice == 'paper':
        print("Computer wins!")
    elif user_choice == 'rock' and computer_choice == 'scissor':
        print("You wins!")
    elif user_choice == 'paper' and computer_choice == 'rock':
        print("You wins!")
    else:
        print('Computer Wins!')

if __name__ == '__main__':
    rock_paper_scissors()
