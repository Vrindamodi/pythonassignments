d={1:10,2:20}
# Using library
for k,v in d.items():
    print(k,v)

# Without library
for k in d:
print(k,d[k])

d = {
    1: "Apple",
    2: "Banana",
    3: "Cherry"
}

# Iterate over keys
print("Keys:")
for key in d:
    print(key)

# Iterate over values
print("\nValues:")
for key in d:
    print(d[key])

# Iterate over key-value pairs
print("\nKey-Value Pairs:")
for key in d:
    print(key, ":", d[key])
