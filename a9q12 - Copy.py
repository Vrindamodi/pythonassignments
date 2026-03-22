def multiply_list(lst):
    result = 1
    for num in lst:
        result = result * num
    return result


# Example usage
numbers = [2, 3, 4, 5]
print("Product of list:", multiply_list(numbers))