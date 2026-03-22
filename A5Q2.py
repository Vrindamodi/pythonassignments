# Take binary input
b = input("Enter a binary number: ")

n = 0  # final decimal value

# Convert each bit manually
for bit in b:
    value = ord(bit) - 48      # convert '0'→0, '1'→1
    n = n * 2 + value          # shift left (×2) and add bit

# Print result
print("Decimal value:", n)
