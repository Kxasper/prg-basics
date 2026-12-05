#100
array = [37,7,19,4,21,8]
def suma(x):
    parzyste=0
    licznik=0
    while licznik<len(x):
        if x[licznik]%2==0:
            parzyste+=1
        licznik+=1
    return parzyste

print(suma(array))

