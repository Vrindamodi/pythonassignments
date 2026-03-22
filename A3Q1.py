for i in range(10):
    h = int(input(f"Enter hours worked by employee {i+1}: "))
    pay = (h - 40) * 12 if h > 40 else 0
    print("Overtime pay =Rs", pay)

employee_number = 1
while employee_number <= 10:
    h = int(input(f"Enter hours worked by employee {employee_number}: "))
    pay = (h - 40) * 12 if h > 40 else 0
    print("Overtime pay = Rs", pay)
    print()
    employee_number += 1