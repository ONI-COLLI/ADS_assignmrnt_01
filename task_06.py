base = int(input("Enter a number: "))
exponent = int(input("Enter an exponent: "))

def power(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base ** exponent
    
print(power(base, exponent))