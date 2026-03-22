n = int(input("Enter n: "))

se = 0   # sum of even numbers
so = 0   # sum of odd numbers

i = 0

while i < n:
    x = int(input("Enter number: "))

    if x % 2 == 0:
        se += x
    else:
        so += x

    i += 1

print("Sum of evens =", se)
print("Sum of odds =", so)
