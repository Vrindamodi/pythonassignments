s = input("Enter a string: ")

found = False

for ch in s:
    if not ('a' <= ch <= 'z' or 'A' <= ch <= 'Z' or '0' <= ch <= '9'):
        found = True
        break

if found:
    print("String contains special character")
else:
    print("No special character found")