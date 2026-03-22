nums = [1, 2, 2]
result = []

for i in range(len(nums)):
    new_list = nums[:i] + nums[i+1:]
    if new_list not in result:   # prevent duplicates
        result.append(new_list)

print("Without using set:")
print(result)


# Function to generate all lists by removing one element
def remove_one_element(lst):
    result = []
    i = 0

    # Find length manually
    length = 0
    for x in lst:
        length = length + 1

    # Generate sublists
    while i < length:
        new_list = []
        j = 0

        while j < length:
            if j != i:
                new_list = new_list + [lst[j]]
            j = j + 1

        result = result + [new_list]
        i = i + 1

    return result


# Example usage
numbers = [1, 2, 3, 4]
output = remove_one_element(numbers)

print("Result:")
for sub in output:
    print(sub)