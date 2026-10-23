
def OddOccurrencesInArray(a):
    a = sorted(a) #Sorts the array in ascending order
    arrayLength = len(a)
    if (arrayLength < 2):
        return a[0] #returns the only number if there cannot be a pair
    for i in range(1, arrayLength, 2):
        if (a[i] != a[i - 1]):
            return a[i - 1]     #returns if the current number
            # is not the same as the last
    return a[arrayLength - 1]   #returns the final number if every number is a pair


A = [9, 3, 9, 3, 9, 7, 9]
print(OddOccurrencesInArray(A))