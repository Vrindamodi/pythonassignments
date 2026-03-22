matchsticks = 21

print("Welcome to the Matchstick Game!")
print("Pick 1 to 4 matchsticks.")
print("Whoever picks the last matchstick loses.\n")

while matchsticks > 1:
    print("\nMatchsticks remaining:", matchsticks)

    # User turn
    user = int(input("Pick 1-4 matchsticks: "))

    if user < 1 or user > 4:
        print("Invalid choice!")
        continue

    if user >= matchsticks:
        print("You cannot pick that many!")
        continue

    matchsticks -= user

    if matchsticks == 1:
        print("\nOnly 1 matchstick left.")
        print("Computer is forced to pick it.")
        print("Computer loses! 🎉 You win!")
        break

    # Computer move (perfect strategy)
    computer = 5 - user
    print("Computer picks:", computer)
    matchsticks -= computer

    if matchsticks == 1:
        print("\nOnly 1 matchstick left.")
        print("You are forced to pick it.")
        print("Computer wins! 😎")
        break