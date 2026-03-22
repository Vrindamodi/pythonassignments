''' calculate average of 4 sem '''

total = 0
count = 0

try:
    for i in range(1, 5):
        s = input(f"Enter marks for sem {i}: ")

        if s == "":
            raise Exception('All 4 marks are required')

        value = int(s)

        if value < 0 or value > 100:
            raise Exception('Value must be between 0 and 100')

        total += value
        count += 1

    avg = total / count
    print("Average =", avg)

except ValueError:
    print("Invalid input (must be integer)")

except Exception as e:
    print(e)