def is_palindrome(s):
    rev = ""

    # Reverse string manually
    for ch in s:
        rev = ch + rev

    # Compare original and reversed
    if s == rev:
        return True
    else:
        return False


# Example usage
print(is_palindrome("madam"))
