n = int(input("Enter n: "))
k = int(input("Enter k: "))

i = 0
found_first = False   # to track first multiple

while i < n:
    x = int(input("Enter number: "))

    if x % k == 0:
        if not found_first:
            # skip the first multiple
            found_first = True
        else:
            # print subsequent multiples
            print(x, end=" ")

    i += 1