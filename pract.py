s = input()
freq = {}
for ch in s:
    if '0' <= ch <= '9':
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
print(freq)