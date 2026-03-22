#for n in range(1, 501):
    #s = sum(int(d)**3 for d in str(n))
    #if n == s: print(n)

print("Armstrong numbers between 1 and 500 are:")

for num in range(1, 501):
    sum = 0
    temp = num

    while temp > 0:
        digit = temp % 10            # extract last digit
        sum += digit ** 3            # cube it and add to sum
        temp //= 10                  # remove last digit

    if num == sum:
        print(num)
        
 n = 1
while n <= 500:
    temp = n
    s = 0
    while temp > 0:
        d = temp % 10
        s += d * d * d
        temp //= 10
    if s == n:
        print(n)
    n += 1