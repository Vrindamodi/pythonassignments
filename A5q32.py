words = ["apple", "banana", "grape", "kiwi"]
k = input("Enter character: ")

# manual length
n = 0
for _ in words:
    n += 1

# bubble sort based on frequency
i = 0
while i < n:
    j = 0
    while j < n - 1:
        
        # count frequency in words[j]
        c1 = 0
        for ch in words[j]:
            if ch == k:
                c1 += 1

        # count frequency in words[j+1]
        c2 = 0
        for ch in words[j+1]:
            if ch == k:
                c2 += 1

        # swap if needed
        if c1 < c2:
            temp = words[j]
            words[j] = words[j+1]
            words[j+1] = temp

        j += 1
    i += 1

print("Sorted list:", words)