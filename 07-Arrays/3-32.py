#na okolo zrobione pewnie
array=[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]

print("before")
for x in array:
    print(x)

print("after")
new_array=[]
new_array.append(array[2])
new_array.append(array[0])
new_array.append(array[1])
for x in new_array:
    print(x)
