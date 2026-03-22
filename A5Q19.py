s = input()
k = int(input())

word = ""
count = 0

for ch in s + " ":
    if ch != " ":
        word += ch
        count += 1
    else:
        if count > k:
            print(word)
        word = ""
        count = 0
