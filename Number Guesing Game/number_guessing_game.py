import random

def load_high_score():
    try:
        with open("high_scores.txt", "r") as file:
            scores = [line.strip().split(",") for line in file.readlines()]
            return [(name, int(score)) for name, score in scores]
    except:
        return []

def save_high_score(name, score):
    try:
        with open("high_scores.txt", "a") as file:
            file.write(f"{name.strip()},{score}\n")
    except:
        pass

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

def main():
    print("\n=== Welcome to the Number Guessing Game! ===")
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ")
        if again.lower() != 'y':
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()