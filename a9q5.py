x = 10  # global variable

def outer_func():
    y = 20
    def inner_func():
        nonlocal y
        global x
        y += 5
        x += 5
        print("Inside inner:", x, y)
    inner_func()
    print("Inside outer:", y)

outer_func()
print("Global x:", x)