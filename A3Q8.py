#n = int(input("Enter a number: "))
#print("Octal:", oct(n)[2:])

num = int(input("Enter a number: "))
n = num
octal = ""

while n > 0:
    remainder = n % 8           # Get remainder when dividing by 8
    octal = str(remainder) + octal   # Build the octal number (in reverse)
    n //= 8                     # Integer division by 8 to reduce the number

print(f"The octal equivalent of {num} is {octal}")

