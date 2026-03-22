def unique_elements(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:  # Check if item is already added
            unique_list.append(item)
    return unique_list

# Example usage
original_list = [1, 2, 2, 3, 4, 4, 5]
new_list = unique_elements(original_list)
print("Original List:", original_list)
print("Unique Elements List:", new_list)
