
def czy_wieksza(array):
    liczba=int(input("Podaj liczbę: "))
    licznik=0
    for x in array:
        if x>liczba:
            licznik+=1
    return licznik

print(czy_wieksza([4,7,2,9,8,99,4,3,6,3]))

