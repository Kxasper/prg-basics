#100
array=['Genowefa', 'Onufry', 'Celestyna', 'Alojzy', 'Pankracy']
def najdluzsze_imie(x):
    najdluzsze=-1
    najdl_imie=''
    for i in range(len(x)):
        aktualne=len(x[i])
        if aktualne>najdluzsze:
            najdluzsze=aktualne
            najdl_imie=x[i]
    return najdl_imie

print('Names:', *array)
print('Longest name:', najdluzsze_imie(array))