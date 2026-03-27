n = int(input("Enter first number: "))
m = int(input("Enter second number: "))

def binominalCoefficient(n, m):
    if m == 0 or m == n:
        return 1
    else:
        return binominalCoefficient(n - 1, m - 1) + binominalCoefficient(n - 1, m)
    
print(binominalCoefficient(n, m))

