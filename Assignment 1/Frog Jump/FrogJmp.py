import math
def FrogJmp(x,y,d):
    return math.ceil((y-x)/d) #rounds up the result of the
    # distance over how far the frog goes each jump


X = 10
Y = 85
D = 30
print(FrogJmp(X,Y,D))