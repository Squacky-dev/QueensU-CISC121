def rotation(a, k):
    if (a == []):
        return a #returns if an empty array is passed in
        # as there is nothing to rotate
    arrayLength = len(a)
    for i in range(k):
        rolloverNum = a[arrayLength-1] #saves the final num in the array
        for j in range(arrayLength-1, 0, -1):
            a[j] = a[j-1] #changes the current num to the num to the left of it
            # i.e. shifting right
        a[0] = rolloverNum #assigns the value of the first num
        # to the last num in the array
    return a


A = [3,8,9,7,6]
K = 3
print(rotation(A, K))

A = [0,0,0]
K = 1
print(rotation(A, K))

A = [1, 2, 3, 4]
K = 4
print(rotation(A, K))

A = []
K = 1
print(rotation(A, K))
