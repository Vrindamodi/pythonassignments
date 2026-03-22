
s = input("Enter a string: ")

sum_d = 0
count = 0

max_d = -1
min_d = 10

for ch in s:
    if '0' <= ch <= '9':
        digit = ord(ch) - ord('0')   # convert char → int OR digit = int(ch)

        sum_d += digit
        count += 1

        # find max manually
        if digit > max_d:
            max_d = digit

        # find min manually
        if digit < min_d:
            min_d = digit

# Output
if count == 0:
    print("No digits found")
else:
    avg = sum_d / count

    print("Sum:", sum_d)
    print("Average:", avg)
    print("Maximum digit:", max_d)
    print("Minimum digit:", min_d)