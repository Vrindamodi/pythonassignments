# Function to check if number is in range
def check_range(num, start, end):
    if num >= start and num <= end:
        return True
    else:
        return False


# Example usage
number = 15
lower = 10
upper = 20

if check_range(number, lower, upper):
    print("Number is within the range")
else:
    print("Number is outside the range")
