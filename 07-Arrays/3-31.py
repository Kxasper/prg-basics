array=[[-38, 19], [5,40],[-7,11],[29,16]]

min_val=array[0][0]
min_col=0
min_row=0

max_val=array[0][0]
max_col=0
max_row=0

for r in range(len(array)):
    for c in range(len(array[r])):
        print(array[r][c])
        if array[r][c]<min_val:
            min_val=array[r][c]
            min_row=r
            min_col=c
        if array[r][c]>max_val:
            max_val=array[r][c]
            max_row=r
            max_col=c

print(f"Najmniejsza: {min_val} (wiersz {min_row}, kolumna {min_col})")
print(f"Największa: {max_val} (wiersz {max_row}, kolumna {max_col})")