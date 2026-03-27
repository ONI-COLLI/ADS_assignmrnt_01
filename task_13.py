import random

n = int(input("Enter length of array: "))

array = []

for i in range(n):
    array.append(random.randint(-100, 100))

print(array)

def sumOfPositiveNumbers(array):
    if not array:
        return 0
    if array[0] > 0:
        return array[0] + sumOfPositiveNumbers(array[1:])
    return sumOfPositiveNumbers(array[1:])

print(sumOfPositiveNumbers(array))