s = input("Enter a string: ") + " "   # add space to handle last word
word_to_find = input("Enter word to find: ")

word = ""
position = 0   # word counter

for ch in s:
    if ch != " ":
        word += ch   # build the current word
    else:
        position += 1
        if word == word_to_find:   # compare directly
            print("Word found at position:", position)
        word = ""   # reset for next word
