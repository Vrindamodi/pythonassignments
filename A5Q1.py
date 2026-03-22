# Take input as a string of digits
s = input("Enter a number: ")

n = 0  # This will store the final integer value

# Convert each character to its numeric value
for c in s:
    digit = ord(c) - 48   # Convert char → digit (ASCII method)
    n = n * 10 + digit    # Shift left by 10 and add the digit

# Print the final integer
print("Converted integer:", n)
