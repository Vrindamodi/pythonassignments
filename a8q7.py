keys = [1, 2, 3]
values = [10, 20, 30]

# manual length
n = 0
for _ in keys:
    n += 1

d = {}

i = 0
while i < n:
    d[keys[i]] = values[i]
    i += 1

print(d)


# Without library
keys = [1, 2, 3]
values = [10, 20, 30]

# manual length (only once)
n = 0
for _ in keys:
    n += 1

d = {}
for i in range(n):
    d[keys[i]] = values[i]

print(d)