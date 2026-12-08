def create_2d_arr(x,y):
    tablica=[]
    for r in range(x):
        wiersz=[]
        for c in range(y):
            wiersz.append(0)
        tablica.append(wiersz)
    return tablica

arr = create_2d_arr(3, 5)
for row in arr:
    for item in row:
        print(item, end=" ")
    print()