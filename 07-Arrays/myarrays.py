def drugi_najwiekszy(array):
    nowa_tablica=(bubblesort(array[:]))
    return nowa_tablica[-2]

def bubblesort(array):
    n=len(array)
    for x in range(n):
        for y in range(n-x-1):
            if array[y]>array[y+1]:
                array[y],array[y+1]=array[y+1],array[y]
    return array

def roznica(array):
    tablica = bubblesort(array[:])
    minimum=tablica[0]
    maksimum=tablica[-1]
    roznica=maksimum-minimum
    return roznica

def mediana(array):
    tablica = bubblesort(array[:])
    n = len(tablica)
    if n % 2 == 0:
        return (tablica[n // 2 - 1] + tablica[n // 2]) / 2
    else:
        return tablica[n // 2]

def naj_najm(array):
    tablica = bubblesort(array[:])
    minimum=tablica[0]
    maksimum=tablica[-1]
    return [minimum,maksimum]

def strings(array):
    napis=''
    for x in array:
        x=str(x)
        napis+=x
        napis+='-'
    return napis[:-1]


