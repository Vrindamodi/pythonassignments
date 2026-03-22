with open("d:/2511/SEM1/PYTHON/PYTHON IN CLASS/PROGRAMS/file.txt", "r") as f:
    text = f.read()

capitals = set()

for ch in text:
    if ch.isupper():
        capitals.add(ch)

print("Unique capital letters:", capitals)
print("Count:", len(capitals))