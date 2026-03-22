def display_info(**kwargs):
    print("Received keyword arguments:")
    for key in kwargs:
        print(key, ":", kwargs[key])

# Calling the function with different keyword arguments
display_info(name="Anjali", age=22, course="BCA")

print("\nAnother example:")

display_info(city="Siliguri", state="West Bengal", country="India")

Or

def calculate_total(**prices):
    total = 0
    for item in prices:
        total += prices[item]
    print("Total Price:", total)

calculate_total(book=200, pen=20, bag=500)