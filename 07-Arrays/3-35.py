def transpose_matrix(m):
    wynik = []
    for c in range(len(m[0])):      
        nowy_wiersz = []
        for r in range(len(m)):    
            nowy_wiersz.append(m[r][c]) 
        wynik.append(nowy_wiersz)
    return wynik

print(transpose_matrix([[1,2,3],[4,5,6],[7,8,9]]))