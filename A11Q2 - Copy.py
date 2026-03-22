with open("d:/2511/SEM1/PYTHON/PYTHON IN CLASS/PROGRAMS/file.txt", "r") as f:
    line_no = 1

    for line in f:
        print(line_no, ":", line.strip())
        line_no += 1