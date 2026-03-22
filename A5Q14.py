s = input()
seen = ""
for ch in s:
    if ch not in seen:
        count = 0
        for x in s:
            if x == ch:
                count += 1
        if count % 2 == 1:
            print(ch, end=" ")
        seen += ch