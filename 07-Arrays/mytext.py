def ile_liter(text):
    licznik=0
    for x in text.split():
        licznik+=1
    return licznik

def bub_sort_lenght(array):
    n=len(array)
    for x in range(n):
        for y in range(n-x-1):
            if len(array[y])<len(array[y+1]):
                array[y],array[y+1]=array[y+1],array[y]
    return array

def posort_wrazy(array):
    posortowane=[]
    for x in array.split():
        posortowane.append(x)
    tablica=bub_sort_lenght(posortowane)
    return tablica
    
def sort_automat(array):
    alfabetycznie=[]
    for x in array.split():
        alfabetycznie.append(x)
    alfabetycznie=sorted(alfabetycznie)
    return alfabetycznie

