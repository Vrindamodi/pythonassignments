# Input size
n = int(input("Enter number of elements: "))

# Input list (one-line input, append separately)
data = []
print("Enter elements:")
for i in range(n):
    x = int(input())
    data.append(x)

# Input k
k = int(input("Enter window size k: "))

result = []

# Sliding window
for i in range(n - k + 1):

    window = data[i:i+k]

    total = 0
    for x in window:
        total += x

    avg = total / k

    var = 0
    for x in window:
        var += (x - avg) ** 2
    var = var / k

    result.append((avg, var))

print(result)



data = [1, 2, 3, 4, 5]
k = 3

result = []

for i in range(len(data) - k + 1):

    window = data[i:i+k]

    # Manual sum calculation
    total = 0
    for x in window:
        total += x

    avg = total / k

    # Variance calculation
    var = 0
    for x in window:
        var += (x - avg) ** 2
    var = var / k

    result.append((avg, var))

print(result)


# Input list size
n = int(input("Enter number of elements: "))

# Input list
data = []
print("Enter elements:")
i = 0
while i < n:
    data.append(int(input()))
    i += 1

# Input k
k = int(input("Enter window size k: "))

# Manual length calculation
length = 0
for _ in data:
    length += 1

result = []

# Sliding window
i = 0
while i <= length - k:
    
    # Manual window creation (no slicing)
    window = []
    j = 0
    while j < k:
        window.append(data[i + j])
        j += 1

    # Manual sum
    total = 0
    for x in window:
        total += x

    avg = total / k

    # Variance
    var = 0
    for x in window:
        var += (x - avg) ** 2
    var = var / k

    result.append((avg, var))

    i += 1

print(result)