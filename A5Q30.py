
def can_be_empty(s, sub):
    
    # base case
    if s == "":
        return True

    # try removing substring at every position
    i = 0
    while i <= len(s) - len(sub):
        
        if s[i:i+len(sub)] == sub:
            new_s = s[:i] + s[i+len(sub):]

            if can_be_empty(new_s, sub):
                return True
        
        i += 1

    return False


# Input
s = input("Enter string: ")
sub = input("Enter substring to remove: ")

if can_be_empty(s, sub):
    print("YES, string can become empty")
else:
    print("NO, cannot become empty")

or

s = input("Enter string: ")
sub = input("Enter substring: ")

changed = True

while changed:
    changed = False
    i = 0

    while i <= len(s) - len(sub):
        if s[i:i+len(sub)] == sub:
            # remove substring
            s = s[:i] + s[i+len(sub):]
            changed = True
            break   # restart from beginning
        i += 1

# final check
if s == "":
    print("YES, string can become empty")
else:
    print("NO, cannot become empty")