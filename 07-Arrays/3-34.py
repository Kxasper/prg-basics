def identity_matrix(n):
    tablica=[]
    for x in range(n):
        wiersz=[]
        for y in range(n):
            wiersz.append(0)
        tablica.append(wiersz)

    for i in range(n):
        tablica[i][i]=1
    return tablica

def print_matrix(m):
    for row in m:
        for item in row:
            print(item, end=" ")
        print()

for size in [3, 5, 8]:
    print_matrix(identity_matrix(size))
    print()