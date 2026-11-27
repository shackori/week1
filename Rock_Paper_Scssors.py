import random

choice = ["rock", "paper", "scissors"]


scores = {
    "player": 0,
    "computer": 0,
    "draws": 0
}

rounds_played = 0

def get_computer_choice():
    return random.choice(choice)

def get_player_choice():
    while True:
        player_input = input("Enter your choice (rock, paper, scissors): ").lower()
        if player_input in choice:
            return player_input
        else:
            print("Invalid choice. Please try again.")

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "draw"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        return "player"
    else:
        return "computer"

def display_scores(scores):
    print("\n========= SCOREBOARD =========")
    print(f"Player: {scores['player']}")
    print(f"Computer: {scores['computer']}")
    print(f"Draws: {scores['draws']}")
    print("==============================")


def play_game():
    global rounds_played
    print("\nWelcome to Rock, Paper, Scissors!")
    while True:
        print("\nChoose your move:")
        player_choice = get_player_choice()
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        winner = determine_winner(player_choice, computer_choice)

        if winner == "player":
            print("You win this round!")
            scores["player"] += 1
        elif winner == "computer":
            print("Computer wins this round!")
            scores["computer"] += 1
        else:
            print("It's a draw!")
            scores["draws"] += 1

        rounds_played += 1
        display_scores(scores)

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            break

    print("\nTotal rounds played:", rounds_played)
    print("Thanks for playing!")


play_game()