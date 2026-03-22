s = input()

res = ""
word = ""
count = 0   # manual length counter

for ch in s + " ":
    if ch != " ":
        word += ch
        count += 1
    else:
        if word != "":
            i = 0
            while i < count:
                c = word[i]

                # first or last character
                if i == 0 or i == count - 1:
                    if 'a' <= c <= 'z':
                        res += chr(ord(c) - 32)
                    else:
                        res += c
                else:
                    res += c

                i += 1

            res += " "

        word = ""
        count = 0   # reset for next word

print(res[:-1])