#100
array=[15, 8, 31, 47, 2, 19]
def licz_srednia(x):
    suma=0
    licznik=0
    while licznik<len(x):
        suma+=x[licznik]
        licznik+=1
    srednia=suma/len(x)
    return f'Średnia to {round(srednia,2)} tablicy: {x}'

print(licz_srednia(array))        