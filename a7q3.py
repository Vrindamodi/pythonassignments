A = [1, 2, 3, 4, 5]
B = [10, 20, 30, 40, 50]
k = 2

# Step 1: Find length
n = len(A)

# Step 2: Reduce k
k = k % n

# Step 3: Right rotation of A
rotated_A = A[-k:] + A[:-k]

# Step 4: Merge by adding elements
result = []
for i in range(n):
    result.append(rotated_A[i] + B[i])

# Step 5: Output
print("Original A:", A)
print("Rotated A:", rotated_A)
print("List B:", B)
print("Result:", result)


# Step 1: Input size
n = int(input("Enter number of elements: "))

# Step 2: Input list A
A = []
print("Enter elements of list A:")
for i in range(n):
    A.append(int(input()))

# Step 3: Input list B
B = []
print("Enter elements of list B:")
for i in range(n):
    B.append(int(input()))

# Step 4: Input k
k = int(input("Enter value of k (rotation): "))

# Step 5: Reduce k
k = k % n

# Step 6: Right rotation of A
rotated_A = A[-k:] + A[:-k]

# Step 7: Merge lists
result = []
for i in range(n):
    result.append(rotated_A[i] + B[i])

# Step 8: Output
print("Original A:", A)
print("Rotated A:", rotated_A)
print("List B:", B)
print("Result:", result)


# Step 1: Input size
n = int(input("Enter number of elements: "))

# Step 2: Input list A
A = []
print("Enter elements of list A:")
for i in range(n):
    A.append(int(input()))

# Step 3: Input list B
B = []
print("Enter elements of list B:")
for i in range(n):
    B.append(int(input()))

# Step 4: Input k
k = int(input("Enter value of k (rotation): "))

# Step 5: Reduce k
k = k % n

# Step 6: Manual Right Rotation
rotated_A = A[:]   # copy list

for _ in range(k):
    last = rotated_A[-1]   # store last element
    
    # shift elements right
    i = n - 1
    while i > 0:
        rotated_A[i] = rotated_A[i - 1]
        i -= 1
    
    rotated_A[0] = last   # put last element in front

# Step 7: Merge lists
result = []
for i in range(n):
    result.append(rotated_A[i] + B[i])

# Step 8: Output
print("Original A:", A)
print("Rotated A:", rotated_A)
print("List B:", B)
print("Result:", result)