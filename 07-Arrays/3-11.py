#100
array1=[1,2,4,3,5,2,3]

def bubblesort(array):
    n=len(array)
    for i in range(n):
        for j in range(n-i-1):
            if array[j]>array[j+1]:
                array[j],array[j+1]=array[j+1],array[j]
    return array

print(bubblesort(array1))