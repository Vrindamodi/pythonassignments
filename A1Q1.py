marks = [int(input(f"Enter marks of subject {i+1}: ")) for i in range(5)]
total = sum(marks)
percent = total / 5
print("Total =", total, "Percentage =", percent)
