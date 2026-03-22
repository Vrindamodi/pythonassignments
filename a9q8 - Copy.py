def lcm(a, b):
    # Find maximum manually
    if a > b:
        max_num = a
    else:
        max_num = b

    # Loop until LCM is found
    while True:
        if max_num % a == 0 and max_num % b == 0:
            return max_num
        max_num = max_num + 1


# Example usage
num1 = 12
num2 = 18

result = lcm(num1, num2)
print("LCM is:", result)
