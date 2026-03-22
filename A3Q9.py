num = 1

while num <= 300:

    if num < 2:
        num += 1
        continue

    i = 2
    is_prime = True

    while i <= num ** 0.5:
        if num % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime:
        print(num, end=" ")

    num += 1