l, b = map(float, input("Enter length and breadth: ").split())
area = l * b
peri = 2 * (l + b)
if area > peri:
    print("Area is greater than perimeter")
else:
    print("Area is not greater than perimeter")
