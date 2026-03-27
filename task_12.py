import random

n = int(input("Enter length of array: "))

array = []

for i in range(n):
    array.append(random.randint(1, 100))

print(array)


def recursive_sum(array):
    if len(array) == 0:
        return 0
    else:
        return array[0] + recursive_sum(array[1:])
    
print(recursive_sum(array))