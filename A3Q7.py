p = n = z = 0
while True:
    x = int(input("\nEnter number (999 to stop): "))
    if x == 999:
        break
    if x > 0:
        p += 1
    elif x < 0:
        n += 1
    else:
        z += 1
print("Positive:", p, "Negative:", n, "Zero:", z)