def add_numbers(*args):
    total = 0

    # manual length
    n = 0
    for _ in args:
        n += 1

    i = 0
    while i < n:
        total += args[i]
        i += 1

    print("Sum =", total)

# Function calls
add_numbers(10, 20)
add_numbers(1, 2, 3, 4, 5)