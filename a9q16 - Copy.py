def count_case(s):
    upper_count = 0
    lower_count = 0
    
    for char in s:
        if 'A' <= char <= 'Z':  # Check ASCII range for uppercase letters
            upper_count += 1
        elif 'a' <= char <= 'z':  # Check ASCII range for lowercase letters
            lower_count += 1
    
    return upper_count, lower_count

# Example usage
text = "Hello World!"
upper, lower = count_case(text)
print(f"Uppercase letters: {upper}")
print(f"Lowercase letters: {lower}")