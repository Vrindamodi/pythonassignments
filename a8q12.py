x = {'key1':1,'key2':3,'key3':2}
y = {'key1':1,'key2':2}

found = False

for k in x:
    for j in y:
        if k == j and x[k] == y[j]:
            print(k, ":", x[k], "is present in both")
            found = True

if not found:
    print("No matching elements found")