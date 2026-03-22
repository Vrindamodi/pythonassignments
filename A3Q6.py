m = 21

while m > 1:
    print(f"There are {m} matchsticks on the table.")
    print("Enter a number of matchsticks you want to pick: ")
    n = int(input())
    if n < 1 or n > 4:
        print("Invalid input. You can only pick 1, 2, 3, or 4 matchsticks.")
        continue
    m -= n
    print(f"You picked {n} matchsticks.")
    print(f"There are {m} matchsticks left on the table.")
    c = 5 - n
    print(f"Computer picked {c} matchsticks.")
    m -= c
    if m == 1:
        print("You lost the game!")
        break



