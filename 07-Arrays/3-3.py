#100
array=[8, 2, 5, 1, 9]
print('Array:', *array)
def potega(x):
    tablica_potegowa=[]
    for z in range(len(x)):
        x[z]=x[z]*x[z]
        tablica_potegowa.append(x[z])
    return tablica_potegowa

    # x[0]=x[0]*x[0]
    # x[1]=x[1]*x[1]
    # x[2]=x[2]*x[2]
    # x[3]=x[3]*x[3]
    # x[4]=x[4]*x[4]
    # return [x[0],x[1],x[2],x[3],x[4]]

print('2nd power:',*potega(array))