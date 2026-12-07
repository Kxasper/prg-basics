
def parz_nieparz(array):
    tablica=[]
    for x in array:
        if x%2==0:
            tablica.append(x)
    for x in array:
        if x%2!=0:
            tablica.append(x)
    return tablica

print(parz_nieparz([4,5,7,2,4,5,7,8,3,5]))

