n = input("Enter a string: ")

def permutation(n, start, end):
    if start == end:
        print(''.join(n))
    else:
        for i in range(start, end + 1):
            n[start], n[i] = n[i], n[start]
            permutation(n, start + 1, end)
            n[start], n[i] = n[i], n[start]

permutation(list(n), 0, len(n) - 1)

