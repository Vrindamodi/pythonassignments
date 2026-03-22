r, s, a = map(int, input("Enter ages of Ram, Shyam, Ajay: ").split())
if r < s and r < a:
    print("Ram is youngest")
elif s < a:
    print("Shyam is youngest")
else:
    print("Ajay is youngest")
