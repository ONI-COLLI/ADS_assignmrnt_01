import random

n = int(input("Enter length of array: "))

array = []

for i in range(n):
    array.append(random.randint(1, 100))

print(array)

def minNumber(array):
    min_num = array[0]
    for num in array:
        if num < min_num:
            min_num = num
    return min_num

print(minNumber(array))