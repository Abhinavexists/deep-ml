def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    sum = 0
    
    for i in range(len(a)):
        sum += (b[i]-a[i])**2
    sum = sum**0.5
    return sum
