# Input strings
a = input("Enter string a: ")
b = input("Enter string b: ")

balanced = True
missing = []

# Keep track of characters we've already checked in 'a'
checked = ""

for ch in a:
    if ch not in checked:   # skip duplicates
        checked += ch
        if ch not in b:
            balanced = False
            missing.append(ch)

print("Balanced:", balanced)

if not balanced:
    print("Missing characters:", missing)