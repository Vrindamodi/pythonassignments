d = {
    1: "Apple",
    2: "Banana",
    3: "Cherry"
}

key = int(input("Enter key to search: "))

found = False

for k in d:   # iteration, not a function
    if k == key:
        found = True
        break

if found:
    print("Key exists")
else:
    print("Key does not exist")