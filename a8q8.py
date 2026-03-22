# Create dictionary
d = {}

n = int(input("Enter number of elements: "))

# Input dictionary
for i in range(n):
    key = int(input("Enter key: "))
    value = int(input("Enter value: "))
    d[key] = value

# Take first element as initial max and min
keys = list(d)
max_key = min_key = keys[0]
max_val = min_val = d[keys[0]]

# Traverse dictionary
for k in d:
    if d[k] > max_val:
        max_val = d[k]
        max_key = k
    if d[k] < min_val:
        min_val = d[k]
        min_key = k

# Output
print("Maximum value:", max_val, "at key", max_key)
print("Minimum value:", min_val, "at key", min_key)



max_key = min_key = None
first = True

for k in d:
    if first:
        max_val = min_val = d[k]
        max_key = min_key = k
        first = False
    else:
        if d[k] > max_val:
            max_val = d[k]
            max_key = k
        if d[k] < min_val:
            min_val = d[k]
            min_key = k

print("Max:", max_val, "at key", max_key)
print("Min:", min_val, "at key", min_key)