def sum_list(lst):
    total = 0
    for num in lst:
        total = total + num
    return total

# Example usage
numbers = [2, 3, 4, 5]

print("Sum of list:", sum_list(numbers))