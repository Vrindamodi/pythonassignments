s = input("Enter string: ")

length = 0
for _ in s:
    length += 1

i = 1
count = 1

while i < length:
    if s[i] == s[i-1]:
        count += 1
    else:
        print(s[i-1], "=", count)
        count = 1
    i += 1

print(s[length-1], "=", count)