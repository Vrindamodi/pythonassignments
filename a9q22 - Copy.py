def square_list():
    result = []
    i = 1

    while i <= 30:
        B = i * i
        result = result + [B]
        i = i + 1

    print("List of squares:", result)


# Example usage
square_list()