def PermMissingElem(a):
    arrayLength = len(a)
    count = 1
    i = 0
    while i < arrayLength:
        if (count == a[i]): #if the next number is in the array
            i = 0 #sets the checker back to the beginning of the array
            count += 1
        else:
            i += 1
    return count

A = [2,3,1,5]
print(PermMissingElem(A))