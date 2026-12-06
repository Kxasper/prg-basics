#100
array1=[4,36,12,28,9,44,5]
array2=[5,1,36]
for x in range(len(array1)):
    if (array1[x] in array2)==False:
        print(array1[x])