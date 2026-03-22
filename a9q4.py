def inner():
    return "Hello from inner function"

def outer():
    print(inner())

outer()
# Output:
# Hello from inner function

OR

def outer_function():
    
    def inner_function():
        return "Hello from inner function"
    
    # accessing inner function
    message = inner_function()
    return message

# function call
result = outer_function()
print(result)
This is also called nested functions in Pytho

OR

def calculator(a, b):
    
    def add(x, y):
        return x + y
    
    def multiply(x, y):
        return x * y
    
    # accessing inner functions
    sum_result = add(a, b)
    product_result = multiply(a, b)
    
    return sum_result, product_result

# function call
result = calculator(5, 3)
print("Sum:", result[0])
print("Product:", result[1])

OR

def greet(name):
    return f"HELLO {name}"

def welcome(name2):
    # calling greet inside welcome
    return greet(name2)

print(greet("VRINDA"))
print(welcome("PYTHON"))
print(greet(13))


OR

def greet(name):
    return f"HELLO {name}"

def welcome(name2):
    print(f"WELCOME {name2}")   # printed first
    return greet(name2)         # returned later

result = welcome("PYTHON")
print("Returned value:", result)

OR

def greet(name="Guest"):
    return f"HELLO {name}"

def welcome(name2="User"):
    print(f"WELCOME {name2}")
    return greet(name2)

print(welcome())