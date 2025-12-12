import random

def computer_throw():
    return random.choice(["rock", "paper", "scissors"])

def get_user_throw():
    while True:
        choice = input("What is your throw? (r/p/s): ").lower()

        if choice == "r":
            return "rock"
        elif choice == "p":
            return "paper"
        elif choice == "s":
            return "scissors"
        else:
            print(choice, "is not a valid throw, please try again.")

def compare_throws(user, computer):
    if user == computer:
        return "tie"
    elif user == "rock" and computer == "scissors":
        return "win"
    elif user == "scissors" and computer == "paper":
        return "win"
    elif user == "paper" and computer == "rock":
        return "win"
    else:
        return "lose"

def play_one_round():
    user = get_user_throw()
    computer = computer_throw()

    print("You threw:", user.upper())
    print("Computer threw:", computer.upper())

    result = compare_throws(user, computer)

    if result == "win":
        print("You win!")
    elif result == "lose":
        print("You lose!")
    else:
        print("It's a tie!")

    return result

def play_again():
    answer = input("Do you want to play again? (yes/no): ").lower()
    return answer == "yes"

def main():
    games_played = 0
    user_wins = 0
    computer_wins = 0

    print("Welcome to PY-Rocks")

    while True:
        result = play_one_round()
        games_played += 1

        if result == "win":
            user_wins += 1
        elif result == "lose":
            computer_wins += 1

        if not play_again():
            break

    print("Games played:", games_played)
    print("User wins:", user_wins)
    print("Computer wins:", computer_wins)
    print("Thanks for playing!")

main()
