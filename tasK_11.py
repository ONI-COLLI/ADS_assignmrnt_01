n = int(input("Enter a number: "))

s = 0

def sumOfPowers(n, s):
    if n == 0:
        return s
    else:
        return sumOfPowers(n - 1, s + n ** 2)