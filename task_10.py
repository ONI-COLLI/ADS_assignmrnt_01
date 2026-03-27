a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
    
print(gcd(a, b))