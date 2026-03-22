count = 0   # total numbers processed

while True:
    num = int(input("Enter a number (<=0 to stop): "))

    if num <= 0:
        break

    count += 1
    iterations = 0

    # Repeat until single digit
    while num > 9:
        temp = num
        digit_sum = 0

        # Calculate digit sum
        while temp > 0:
            digit = temp % 10
            digit_sum += digit
            temp = temp // 10

        num = digit_sum
        iterations += 1

    print("Iterations:", iterations, ", Final digit:", num)

print("Total numbers processed:", count)