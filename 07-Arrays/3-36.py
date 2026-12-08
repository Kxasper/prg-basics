def flatten(arr):   
    nowa=[]
    for x in range(len(arr)):
        print(arr[x])
        for y in range(len(arr[x])):
            nowa.append(arr[x][y])
    return nowa

arr=[[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]]
print(flatten(arr))