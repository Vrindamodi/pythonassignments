cost = 6000
salvage = 2000
i = 1

while True:
    total_earning = i * 1000 - cost + salvage
    alt_invest = 0.12 * 6000 * i
    if total_earning > alt_invest:
        print("Minimum life of machine =", i, "years")
        break
    else:
        i += 1


