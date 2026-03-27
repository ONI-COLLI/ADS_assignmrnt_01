n = int(input("Enter a number: "))

def primeNumber(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
        
    return True

if primeNumber(n):
    print(f"{n} is a prime")    
else:
    print(f"{n} is not a prime")