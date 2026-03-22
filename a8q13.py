# Using library
d={'x':list(range(11,20)),
   'y':list(range(21,30)),
   'z':list(range(31,40))}

print(d['x'][4])
print(d['y'][4])
print(d['z'][4])

# Without library
d={}
d['x']=[11,12,13,14,15,16,17,18,19]
d['y']=[21,22,23,24,25,26,27,28,29]
d['z']=[31,32,33,34,35,36,37,38,39]

print(d['x'][4])
print(d['y'][4])
print(d['z'][4])

d = {}

# Create lists using + operator
x_list = []
y_list = []
z_list = []

i = 11
while i <= 19:
    x_list = x_list + [i]
    i += 1

i = 21
while i <= 29:
    y_list = y_list + [i]
    i += 1

i = 31
while i <= 39:
    z_list = z_list + [i]
    i += 1

# Create dictionary
d['x'] = x_list
d['y'] = y_list
d['z'] = z_list

# Access 5th value
print(d['x'][4])
print(d['y'][4])
print(d['z'][4])

# Print full dictionary
for k in d:
    print(k, "has value", d[k])