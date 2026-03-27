import random

n = int(input("Enter length of array: "))

array = []

for i in range(n):
    array.append(random.randint(1, 100))

print(array)

def averageNumber(array):
    total = 0
    for num in array:
        total += num
    return total / len(array)

print(averageNumber(array))