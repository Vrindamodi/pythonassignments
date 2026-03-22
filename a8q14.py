# Original dictionary
d = {
    'Cierra Vega': 175,
    'Alden Cantrell': 180,
    'Kierra Gentry': 165,
    'Pierre Cox': 190
}

# New filtered dictionary
result = {}

# Filter values > 170
for k in d:
    if d[k] > 170:
        result[k] = d[k]

print("Marks greater than 170:")
print(result)