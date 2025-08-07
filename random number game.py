import random

def number_guessing_game():
    number = random.randint(1,100)
    attempts = 0
    print("welcome to number guessing game.")
    print("please guess a number from 1 to 100")

    while True:
        user_input = int(input("enter a number :"))
        attempts += 1
        try:
            if user_input < 1 and user_input > 100:
                print("please enter a number between 1 to 100")
            elif user_input < number:
                print("the number that you entered is too low")
            elif user_input > number:
                print("the number that you entered is too high")
            else:
                print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")

        except ValueError:
            print("please enter a number.")

number_guessing_game()