a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

def sumOfFirstNPowers(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base ** exponent + sumOfFirstNPowers(base, exponent - 1)
    
print(sumOfFirstNPowers(a, b))