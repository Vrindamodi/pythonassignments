n = input("Enter a 5-digit number: ")

d1 = (int(n[0]) + 1) % 10
d2 = (int(n[1]) + 1) % 10
d3 = (int(n[2]) + 1) % 10
d4 = (int(n[3]) + 1) % 10
d5 = (int(n[4]) + 1) % 10

new_number = f"{d1}{d2}{d3}{d4}{d5}"
print("New number =", new_number)

#n= input("Enter a 5-digit number: ")
#print("".join(str((int(d)+1)%10) for d in n))

