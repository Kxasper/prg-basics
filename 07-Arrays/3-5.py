#100
array=[15, 8, 31, 47, 2, 19]
def tablica_srednia(x):
    suma=0
    for i in range(len(x)):
        suma+=x[i]
    srednia=suma/len(x)
    return f'Średnia to {round(srednia,2)} tablicy: {x}'

print(tablica_srednia(array))