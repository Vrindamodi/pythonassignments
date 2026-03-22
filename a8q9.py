s="MCA1stsem"

d={}
i=1
for ch in s:
    d[ch]=i
    i+=1
print(d)


OR FREQ

s = input("Enter string: ")

d = {}
i = 0

while i < len(s):
    ch = s[i]
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1
    i += 1

print("Frequency:", d)