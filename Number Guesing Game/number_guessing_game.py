# Import the random module so we can generate random numbers for the game.
import random

#--------------------------------------
# This function loads high scores from a text file and returns them as a list of tuples.
# Each tuple contains a player's name and their score (number of attempts).
# If the file doesn't exist or can't be read, it returns an empty list.
# --------------------------------------
def load_high_score():
    try:
        with open("high_scores.txt", "r") as file:
            scores = [line.strip().split(",") for line in file.readlines()]
            return [(name, int(score)) for name, score in scores]
    except:
        return []

#--------------------------------------
# This function saves a player's name and score to a text file.
# It appends the new score to the file, so previous scores are not overwritten.
# If the file can't be written to, it simply ignores the error.
#--------------------------------------
def save_high_score(name, score):
    try:
        with open("high_scores.txt", "a") as file:
            file.write(f"{name.strip()},{score}\n")
    except:
        pass

#--------------------------------------
# This function allows the player to choose a difficulty level for the game.
# It returns the lower and upper bounds for the random number and the maximum number of attempts based on the chosen difficulty.
# The player can choose between Easy, Medium, and Hard levels, which correspond to different ranges
# and attempt limits.
#--------------------------------------
def choose_difficulty():
    
    low, high, max_attempts = 0, 0, 0
    
    print("\nChoose a difficulty level:")
    print("1. Easy (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard (5 attempts)")   
    while True:
        choice = input("Enter your choice (1, 2, or 3): ")
        if choice == '1':
            low, high = 1, 50
            max_attempts = 10
            return low, high, max_attempts
        elif choice == '2':
            low, high = 1, 100
            max_attempts = 7
            return low, high, max_attempts
        elif choice == '3':
            low, high = 1, 500
            max_attempts = 5
            return low, high, max_attempts
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

#--------------------------------------
# This function provides feedback to the player based on how close their guess is to the secret number.
# It calculates the absolute difference between the guess and the secret number and returns a message indicating whether the guess is correct, very close, close, far, or very far.
# The feedback also includes suggestions on whether to guess higher or lower based on the player's current guess
#--------------------------------------
def give_feedback(secret, guess):
    difference = abs(secret - guess)
    if difference == 0:
        return "Correct! 🎉"
    elif difference <= 5:
        if guess < secret:
            return "Very close! Try a little higher 🔥"
        else:
            return "Very close! Try a little lower 🔥"
    elif difference <= 15:
        if guess < secret:
            return "Close 🙂 Try higher"
        else:
            return "Close 🙂 Try lower"
    elif difference <= 30:
        if guess < secret:
            return "Far. Aim higher"
        else:
            return "Far. Aim lower"
    else:
        if guess < secret:
            return "Very far ❄️ Go much higher"
        else:
            return "Very far ❄️ Go much lower"

#---------------------------------------
# This function contains the main logic for playing the number guessing game.
# It first calls the choose_difficulty function to set the range and attempts, then generates a
# random secret number within that range. It also loads the current high scores and displays the best score if available.
# The player is prompted to enter their guesses, and feedback is provided after each guess. If
# the player guesses correctly, they are congratulated and given the option to save their score if it's a new high score. If they run out of attempts without guessing correctly, the game reveals the secret number.
#---------------------------------------
def play_game():
    low, high, max_attempts = choose_difficulty()
    secret_number = random.randint(low, high)
    attempts = 0
    
    high_scores = load_high_score()  # list of tuples [(name, score), ...]
    if high_scores:
        best_score = min(high_scores, key=lambda x: x[1])  # get tuple with lowest score
        print(f"Current High Score: {best_score[1]} attempts by {best_score[0]}")
    else:
        best_score = None
        print("No high score yet. You could set the first one!")

    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts}: Enter your guess between {low} and {high}: "))
            if guess < low or guess > high:
                print(f"Please enter a number between {low} and {high}.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        attempts += 1
        remaining = max_attempts - attempts
        feedback = give_feedback(secret_number, guess)
        print(feedback)

        if guess == secret_number:
            print(f"You guessed the number in {attempts} attempts! 🎉")
            if best_score is None or attempts < best_score[1]:
                name = input("Congratulations! You set a new high score! Enter your name: ")
                save_high_score(name, attempts)
            break
        else:
            print(f"You have {remaining} attempts left.\n")
    
    if attempts == max_attempts and guess != secret_number:
        print(f"Game over! The secret number was {secret_number}.")

#--------------------------------------
# This is the main function that starts the game. It welcomes the player and calls the play
# function to start the game loop. After each game, it asks the player if they want to play again. 
# If the player chooses not to play again, it thanks them for playing and exits.
#--------------------------------------
def main():
    print("\n=== Welcome to the Number Guessing Game! ===")
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ")
        if again.lower() != 'y':
            print("Thanks for playing! Goodbye!")
            break

#--------------------------------------
# This checks if the script is being run directly (as the main program) and if so, it calls the main function to start the game.
#--------------------------------------
if __name__ == "__main__":
    main()