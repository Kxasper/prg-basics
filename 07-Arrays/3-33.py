#tez zrobione na okolo
array=[[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]]

print("before")
for x in array:
    for y in x:
        print(y,end=' ')
    print()

for r in range(len(array)):
    array[r][0],array[r][-1]=array[r][-1],array[r][0]

print("after")
for x in array:
    for y in x:
        print(y,end=' ')
    print()