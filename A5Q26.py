# Dictionaries
units = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19
}

tens = {
    "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70,
    "eighty": 80, "ninety": 90
}

scales = {
    "hundred": 100,
    "thousand": 1000,
    "million": 1000000,
    "billion": 1000000000
}

# Input
text = input("Enter number in words: ").lower()

# Replace hyphen words like twenty-one → twenty one
text = text.replace("-", " ")

words = text.split()

total = 0
current = 0

for word in words:

    if word == "and":
        continue

    elif word in units:
        current += units[word]

    elif word in tens:
        current += tens[word]

    elif word == "hundred":
        if current == 0:
            current = 1
        current *= 100

    elif word in scales:
        if current == 0:
            current = 1
        current *= scales[word]
        total += current
        current = 0

    else:
        print("Invalid word:", word)
        break

else:
    total += current
    print("Converted number:", total)
