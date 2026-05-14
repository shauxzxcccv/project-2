import random

def choose_difficulty():
    while True:
        difficulty = input(f"Choose difficulty (easy / medium / hard): \n").lower()

        if difficulty in ["easy", "medium", "hard"]:
            return difficulty
        else:
            print(f"\nInvalid choice! Please try again.\n")


def play_game(difficulty):
    if difficulty == "easy":
        number = random.randint(1, 100)
        attempts = 7
       
    elif difficulty == "medium":
        number = random.randint(1, 100)
        attempts = 5
       
    else:
        number = random.randint(1, 100)
        attempts = 3
       

    print(f"\nI have thought of a number! You have {attempts} attempts.\n")

    while attempts > 0:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == number:
            print(f"\nCongratulations! You won!\n")
            return
        elif guess > number:
            print("\nToo high\n")
        else:
            print("\nToo low\n")

        attempts -= 1
        print(f"Attempts left: {attempts}\n")

    print(f"\n You lost! The number was: {number}\n")
    




def ask_play_again():
    while True:
        again = input(f"\nPlay again? (yes/no): \n").lower()

        if again in ["yes", "no"]:
            return again == "yes"
        else:
            print(f"\nPlease enter 'yes' or 'no'.\n")


def welcome ():
    print("\nWelcome to the 'Guess the Number' game!\n")
    while True:
        difficulty = choose_difficulty()
        play_game (difficulty)
        
        if not ask_play_again():
            print(f"\nGoodbye!\n")
            break


welcome()