#100
array=[15, 8, 31, 47, 2, 19]
print('existed array', *array)
def sorted_reverse(x):
    zmiana_kolenosci=[]
    for i in range(len(x)):
        zmiana_kolenosci.append(x[-i-1])
    return zmiana_kolenosci

print('reverse array:',*sorted_reverse(array))