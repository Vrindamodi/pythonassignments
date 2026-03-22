s = input()

word = ""
count = 0   # to count characters manually

for ch in s + " ":
    if ch != " ":
        word += ch
        count += 1
    else:
        if count % 2 == 0 and word != "":
            print(word)
        word = ""
        count = 0