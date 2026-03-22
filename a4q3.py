n = int(input("Enter number of elements: "))

i = 0
expect_even = "even"   # start expecting even

print("Filtered sequence:", end=" ")

while i < n:
    x = int(input("Enter number: "))

    if expect_even == "even" and x % 2 == 0:
        print(x, end=" ")
        expect_even = "odd"   # now expect odd

    elif expect_even == "odd" and x % 2 != 0:
        print(x, end=" ")
        expect_even = "even"   # now expect even

    i += 1