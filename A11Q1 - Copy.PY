with open("d:/2511/SEM1/PYTHON/PYTHON IN CLASS/PROGRAMS/file.txt", "r") as f:
    text = f.read().lower()   # convert to lowercase

words = text.split()

to_count = 0
the_count = 0

for w in words:
    if w == "to":
        to_count += 1
    if w == "the":
        the_count += 1

print("Count of 'to' :", to_count)
print("Count of 'the':", the_count)

# with open("file.txt", "r") as f:
#     text = f.read().lower()

# words = text.split()

# count = {"to": 0, "the": 0}

# for w in words:
#     if w == "to":
#         count["to"] += 1
#     if w == "the":
#         count["the"] += 1

# print("Count of 'to' :", count["to"])
# print("Count of 'the':", count["the"])
