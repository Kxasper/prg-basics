tekst=[]
with open('08-FileHandling/pets.txt') as f:
    for line in f:
        tekst.append(line.strip())
suma=0
for x in tekst:
    suma+=len(x.split())
print(suma)