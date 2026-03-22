import json

count = 0   
total = 0
lst = []
d = {}

with open("d:/2511/SEM1/PYTHON/PYTHON IN CLASS/PROGRAMS/input.txt", "r") as file:
    for t in file:
        num = int(t.strip())
        lst.append(num)
        count += 1
        total += num

d['count'] = count
d['sum'] = total

# Write to output file properly
with open('output.txt', 'w') as file2:
    file2.write(f"{count} input items\n")
    file2.write(f"Sum = {total}\n")
    json.dump({"numbers": lst, "summary": d}, file2, indent=4)

print('Done')

import os
print(os.getcwd())