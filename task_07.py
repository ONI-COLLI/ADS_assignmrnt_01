import random

n = int(input("Enter length of array: "))

array = []

for i in range(n):
    array.append(random.randint(1, 100))

print(array)

def reverseArray(array):
    if len(array) <= 1:
        return array
    return reverseArray(array[1:]) + [array[0]]
    