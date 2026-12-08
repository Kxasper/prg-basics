array= [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]] 
for r in range(5):
    for c in range(5):
        array[r][c]=(r+1)*(c+1)

for x in array:
    for y in x:
        print(y, end=" ")
    print()