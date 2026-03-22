def reverse_string(s):
    reversed_str = ""  # Initialize empty string
    
    for char in s:
        reversed_str = char + reversed_str  # Add character at the beginning
    
    return reversed_str


# Example usage
input_str = "Hello, World!"

print("Original String:", input_str)
print("Reversed String:", reverse_string(input_str))
