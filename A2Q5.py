health, age, city, sex = input("Enter health age city sex: ").split()
health, city, sex = health.lower(), city.lower(), sex.lower()
age = int(age)

if health == "excellent" and 25 <= age <= 35 and city == "city":
    if sex == "male":
        print("Insured: Yes, Premium Rs.4/thousand, Max Rs.2L")
    else:
        print("Insured: Yes, Premium Rs.3/thousand, Max Rs.1L")
elif health == "poor" and 25 <= age <= 35 and city == "village" and sex == "male":
    print("Insured: Yes, Premium Rs.6/thousand, Max Rs.10,000")
else:
    print("Not insured")
