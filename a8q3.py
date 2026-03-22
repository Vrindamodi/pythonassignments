dic1 = {1:10, 2:20, 4:6}
dic2 = {3:30, 4:40, 5:2}
dic3 = {5:50, 6:60}

result = {}

# Add dic1
for k in dic1:
    result[k] = dic1[k]

# Add dic2
for k in dic2:
    if k in result:
        result[k] = result[k] + dic2[k]
    else:
        result[k] = dic2[k]

# Add dic3
for k in dic3:
    if k in result:
        result[k] = result[k] + dic3[k]
    else:
        result[k] = dic3[k]

print("Result:", result)