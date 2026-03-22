import random
import string

target = "aB3@"

# Allowed characters: letters + digits + special characters
characters = string.ascii_letters + string.digits + string.punctuation

attempts = 0

while True:
    attempts += 1
    generated = ""

    for _ in range(len(target)):
        generated += random.choice(characters)

    print(generated)

    if generated == target:
        print("\nTarget string generated!")
        print("Attempts:", attempts)
        break


target = input("Enter target string: ")

# create initial string of same length (all 'a')
guess = ""
for _ in target:
    guess += "a"

attempts = 0

while guess != target:
    new_guess = ""
    
    i = 0
    while i < len(target):
        
        # if already correct, keep it
        if guess[i] == target[i]:
            new_guess += guess[i]
        else:
            # move one step toward target character
            if guess[i] < target[i]:
                new_guess += chr(ord(guess[i]) + 1)
            else:
                new_guess += chr(ord(guess[i]) - 1)
        
        i += 1

    guess = new_guess
    attempts += 1
    print("Attempt", attempts, ":", guess)

print("Target reached!")