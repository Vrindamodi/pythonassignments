#without ord
#i = 0
#while i < 256:
   # print(i, "=", chr(i))
    #i += 1

i = 0
while i <= 255:
    ch = chr(i)
    print(ord(ch), "=", ch)
    i += 1


i = 0
while i <= 255:
    print(i, chr(i))
    i += 1