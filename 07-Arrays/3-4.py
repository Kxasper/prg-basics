#100
array=[-15, 8, -31, 47, -2, 19]
def najm_i_najw(x):
    najwieksza=-x[0]
    najmniejsza=x[0]
    aktualna=0
    for i in range(len(x)):
        aktualna=x[i]
        if aktualna<najmniejsza:
            najmniejsza=aktualna
        if aktualna>najwieksza:
            najwieksza=aktualna
    return najmniejsza,najwieksza


print(najm_i_najw(array))