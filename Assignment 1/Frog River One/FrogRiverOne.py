def FrogRiverOne(x, a):
    arrayLength = len(a)
    uniqueElements = set(a)
    if (len(uniqueElements) < x):
        return -1 #if there are not enough possible positions for leafs to fall
        # than the frog cannot cross

    countElems = set()
    count = 1
    for i in range(arrayLength):
        if (a[i] not in countElems): #if there is not already a leaf there
            countElems.add(a[i])
            count += 1
        if (count > x):
            return i


X = 5
A = [1, 3, 1, 4, 2, 3, 5, 4]
print(FrogRiverOne(X, A))