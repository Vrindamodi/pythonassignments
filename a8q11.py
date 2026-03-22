d1 = {'dress':23, 'pant':45, 'shoe':12, 'bungle':55, 'book':8}

# Work on a copy (important)
d = d1.copy()

# Find top 3 manually
for i in range(3):

    # Safe initialization
    for k in d:
        max_key = k
        max_val = d[k]
        break

    # Find max
    for k in d:
        if d[k] > max_val:
            max_val = d[k]
            max_key = k

    # Print result
    print(max_key, max_val)

    # Remove that item
    del d[max_key]