#a, b = map(int, input("Enter two numbers: ").split())
#print(a, "raised to", b, "=", a ** b)

a = int(input("Enter the base number: "))
b = int(input("Enter the exponent: "))

result = 1
count = 1

while count <= b:
    result *= a
    count += 1

print(f"{a} raised to the power {b} is {result}")

base = int(input("\nEnter base: "))
power = int(input("Enter power: "))
res = 1
i = 1
while i <= power:
    res *= base
    i += 1
print("Result =", res)
