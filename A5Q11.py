s = input("Enter a string: ")

result = ""
for c in s:
    if c not in result:
        result += c

print("String after removing duplicates:", result)
