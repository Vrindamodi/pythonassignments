def is_perfect(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total == n

print(is_perfect(28))
# Output:
# True

OR

def is_perfect_number(n):
    if n <= 0:
        return False  # Perfect numbers are positive integers
    
    sum_divisors = 0
    for i in range(1, n):  # Check all numbers less than n
        if n % i == 0:      # If i is a divisor
            sum_divisors += i
    
    return sum_divisors == n

# Example usage
num = 28
if is_perfect_number(num):
    print(f"{num} is a perfect number")
else:
    print(f"{num} is not a perfect number")