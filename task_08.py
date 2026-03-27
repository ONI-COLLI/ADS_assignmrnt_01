s = input("Enter a string: ")

def isAllDigit(s):
    for char in s:
        if char in "0123456789":
            continue
        else:
            return False
    return True

if isAllDigit(s):
    print(f"{s} is all digit") 
else:
    print(f"{s} is not all digit")