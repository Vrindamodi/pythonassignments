ids = ['S001', 'S002', 'S003', 'S004']
names = ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
marks = [85, 98, 89, 92]

result = []

# manual length
n = 0
for _ in ids:
    n += 1

for i in range(n):
    TEMP = {}
    TEMP[ids[i]] = {names[i]: marks[i]}
    result.append(TEMP)

print(result)