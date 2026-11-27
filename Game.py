import random


secret_number = random.randint(1, 10)  # generates a random number between 1 and 10
guess = 0
#secret_number is the variable
#random.randint(1, 10) generates a random integer between 1 and 10, inclusive. This number is stored in the variable secret_number, which can be used later in the code for comparison or other operations.
while guess != secret_number:
   guess = int(input("Guess a number between 1 and 10: "))  # prompts the user to input a guess
   if guess == secret_number:
      print("You won!")
   elif guess < secret_number:
      print("too low!")
   else:
      print("too high!")
print("The secret number was:", secret_number)  # reveals the secret number after the guess