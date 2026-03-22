# Input size
n = int(input("Enter number of elements: "))

# Input list
arr = []
print("Enter elements:")
for i in range(n):
    arr.append(int(input()))

longest = []
longest_len = 0

for i in range(1, n - 1):

    if arr[i-1] < arr[i] and arr[i] > arr[i+1]:

        left = i
        while left > 0 and arr[left-1] < arr[left]:
            left -= 1

        right = i
        while right < n - 1 and arr[right] > arr[right+1]:
            right += 1

        mountain = arr[left:right+1]

        # Manual length of mountain
        m_len = 0
        for _ in mountain:
            m_len += 1

        if m_len > longest_len:
            longest = mountain
            longest_len = m_len

# Output
if longest_len > 0:
    print("Length:", longest_len)
    print("Subsequence:", longest)
else:
    print("None")
    
    
    
arr = [2, 1, 4, 7, 3, 2, 5]

longest = []

for i in range(1, len(arr)-1):

    if arr[i-1] < arr[i] and arr[i] > arr[i+1]:

        left = i
        while left > 0 and arr[left-1] < arr[left]:
            left -= 1

        right = i
        while right < len(arr)-1 and arr[right] > arr[right+1]:
            right += 1

        mountain = arr[left:right+1]

        if len(mountain) > len(longest):
            longest = mountain

if longest:
    print("Length:", len(longest))
    print("Subsequence:", longest)
else:
    print("None")





# Longest Increasing–Then–Decreasing Subsequence (Peak Detection)

# -------- INPUT SECTION --------

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter the elements: ").split()))

# -------- VALIDATION --------

if n < 3:
    print("None (At least 3 elements required)")
    exit()

# -------- PROCESSING SECTION --------

longest_peak = []

i = 1
while i < n - 1:
    # Check if nums[i] is a peak
    if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:

        # Find left boundary of increasing part
        left = i - 1
        while left > 0 and nums[left] > nums[left - 1]:
            left -= 1

        # Find right boundary of decreasing part
        right = i + 1
        while right < n - 1 and nums[right] > nums[right + 1]:
            right += 1

        # Extract peak subarray
        current_peak = nums[left:right + 1]

        # Update longest peak if needed
        if len(current_peak) > len(longest_peak):
            longest_peak = current_peak

        i = right
    else:
        i += 1

# -------- OUTPUT SECTION --------

if len(longest_peak) == 0:
    print("\nNone (No valid increasing-then-decreasing subsequence found)")
else:
    print("\nLongest Peak Subsequence:", longest_peak)
    print("Length of Longest Peak:", len(longest_peak))
