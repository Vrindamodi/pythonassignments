s = input("Enter numbers: ")

# Step 1: Extract numbers
nums = []
word = ""

for ch in s + " ":
    if ch != " ":
        word += ch
    else:
        if word != "":
            nums.append(word)
        word = ""

# Step 2: Find longest increasing digit-sum sequence
max_seq = []
curr_seq = []

max_len = 0
curr_len = 0

prev_sum = -1

for num in nums:

    # compute digit sum manually
    total = 0
    for d in num:
        total += int(d)

    if total > prev_sum:
        curr_seq.append(num)
        curr_len += 1
    else:
        if curr_len > max_len:
            max_len = curr_len
            max_seq = curr_seq
        curr_seq = [num]
        curr_len = 1

    prev_sum = total

# final check
if curr_len > max_len:
    max_seq = curr_seq
    max_len = curr_len

# Output
print("Longest subsequence:", max_seq)
print("Length:", max_len)