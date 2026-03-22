n = int(input("How many numbers do you want to input? "))

print("Enter", n, "integers:")

# Read first number separately
prev = int(input("Enter number: "))
i = 1

block_count = 0
current_length = 1
longest = 1

while i < n:
    curr = int(input("Enter number: "))

    if curr > prev:
        current_length += 1
    else:
        block_count += 1
        if current_length > longest:
            longest = current_length
        current_length = 1

    prev = curr
    i += 1

# Handle last block
block_count += 1
if current_length > longest:
    longest = current_length

print("Number of increasing blocks:", block_count)
print("Length of longest block:", longest)

or

# Input 8 integers into a list
arr = []
i = 0

print("Enter 8 integers:")

while i < 8:
    x = int(input("Enter number: "))
    arr.append(x)
    i += 1

# Initialize variables
block_count = 0
current_length = 1
longest = 1

i = 1   # start from second element

while i < len(arr):
    if arr[i] > arr[i - 1]:
        current_length += 1
    else:
        block_count += 1
        if current_length > longest:
            longest = current_length
        current_length = 1
    i += 1

# Handle last block
block_count += 1
if current_length > longest:
    longest = current_length

print("Number of increasing blocks:", block_count)
print("Length of longest block:", longest)

