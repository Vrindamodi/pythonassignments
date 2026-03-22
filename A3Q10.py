count = int(input("\nHow many numbers? "))
i = 1
num = int(input("Enter number: "))
mx = mn = num
while i < count:
    num = int(input("Enter number: "))
    if num > mx:
        mx = num
    if num < mn:
        mn = num
    i += 1
print("Range =", mx - mn)