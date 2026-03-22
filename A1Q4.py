amt = int(input("Enter amount in hundreds: "))
n100 = amt // 100
amt %= 100
n50 = amt // 50
amt %= 50
n10 = amt // 10
print("100s:", n100, "50s:", n50, "10s:", n10)
