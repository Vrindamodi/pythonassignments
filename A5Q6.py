s = input("Enter a string: ")

result = ""

# Step 1: Find length manually
length = 0
for ch in s:
    length += 1

# Step 2: Find half
half = length // 2

# Step 3: Process using while loop
i = 0
while i < length:
    ch = s[i]

    if i < half and 'a' <= ch <= 'z':
        # manual lowercase → uppercase
        result += chr(ord(ch) - 32)
    else:
        result += ch

    i += 1

print("Result:", result)