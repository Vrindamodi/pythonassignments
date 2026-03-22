with open("d:/2511/SEM1/PYTHON/PYTHON IN CLASS/PROGRAMS/file.txt", "r") as file:
   
    txt1 = file.readline()
    txt2 = file.readline()

print(txt1.strip())
print(txt2.strip())

with open('output.txt', 'w') as file2:
  file2.write(txt1 + txt2)

# OR

# file = open('text.txt', 'r')

# txt1 = file.readline()
# print(txt1.strip())

# txt2 = file.readline()
# print(txt2.strip())

# file2 = open('output.txt', 'w')
# file2.write(txt1 + txt2)

# file.close()
# file2.close()
