s = input("Enter a string: ")

a = False
e = False
i = False
o = False
u = False

for ch in s:
    if ch == 'a' or ch == 'A':
        a = True
    elif ch == 'e' or ch == 'E':
        e = True
    elif ch == 'i' or ch == 'I':
        i = True
    elif ch == 'o' or ch == 'O':
        o = True
    elif ch == 'u' or ch == 'U':
        u = True

if a and e and i and o and u:
    print("String contains all vowels")
else:
    print("String does NOT contain all vowels")
