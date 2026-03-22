s = input("Enter string: ")

original = s
count = 0

while True:
    # rotate right by 1
    last = s[-1]
    s = last + s[:-1]

    count += 1

    if s == original:
        break

print("Minimum rotations:", count)
Or

s = input("Enter string: ")

original = s
count = 0

# manual length
n = 0
for _ in s:
    n += 1

while True:
    # take last character
    last = s[n - 1]

    # shift characters right manually
    new_s = last
    i = 0
    while i < n - 1:
        new_s += s[i]
        i += 1

    s = new_s
    count += 1

    if s == original:
        break

print("Minimum rotations:", count)