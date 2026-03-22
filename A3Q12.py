sum = 0

for i in range(1, 8):       # loop for 1 to 7
    fact = 1
    for j in range(1, i + 1):  # inner loop for factorial
        fact *= j
    sum += i / fact

print("Sum of the series =", sum)

