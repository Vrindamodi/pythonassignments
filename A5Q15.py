lst = ["apple","banana","grape"]
ch = input()
cnt = 0
for w in lst:
    for c in w:
        if c == ch: cnt+=1
print(cnt)


OR

n = int(input("Enter number of strings: "))
lst = []

# Taking input manually
i = 0
while i < n:
    s = input("Enter string: ")
    lst += [s]
    i += 1

ch = input("Enter character to count: ")

total_count = 0

# Traversing list without len()
for word in lst:
    # Traversing each string without len()
    for letter in word:
        if letter == ch:
            total_count += 1

print("Total frequency of", ch, "=", total_count)