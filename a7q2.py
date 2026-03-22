sales = [
    [5, 3, 0, 2],
    [7, 0, 2, 1],
    [0, 1, 4, 0]
]

# Manual length calculation
days = 0
for _ in sales:
    days += 1

products = 0
for _ in sales[0]:
    products += 1

# Step 1: Initialize totals
totals = [0] * products

# Step 2: Compute total sales per product
for day in sales:
    for i in range(products):
        totals[i] += day[i]

# Step 3: Find max and min manually
max_total = totals[0]
min_total = totals[0]

for i in range(1, products):
    if totals[i] > max_total:
        max_total = totals[i]
    if totals[i] < min_total:
        min_total = totals[i]

# Step 4: Print summary
print("Total Sales Per Product:")
i = 0
while i < products:
    print("Product", i+1, ":", totals[i])
    i += 1

print("\nProduct(s) with Maximum Sales:")
i = 0
while i < products:
    if totals[i] == max_total:
        print("Product", i+1)
    i += 1

print("\nProduct(s) with Minimum Sales:")
i = 0
while i < products:
    if totals[i] == min_total:
        print("Product", i+1)
    i += 1