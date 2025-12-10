import random
print("Welcome to the Number Guessing Game")

random_number = random.randint(1,100)
print(random_number)
user_guess = int(input('Pick a number "1-100": '))
print(user_guess)

while user_guess != random_number:
    if user_guess > random_number:
        print("your guess is too high")
    else:
        print("your guess is too low")
    user_guess = int(input("please guess again"))

if user_guess == random_number:
    print("you won!")