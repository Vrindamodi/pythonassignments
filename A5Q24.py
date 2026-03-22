s=input()
res=""
for ch in s:
    if ch==",": res+="."
    elif ch==".": res+=","
    else: res+=ch
print(res)