import re
plik=input("Podaj nazwę pliku: ")

dane=[]
try:
    with open('08-FileHandling/'+plik) as f:
        for line in f:
            dane.append(line.strip())
except FileNotFoundError:
    print("Plik nie istnieje")



licznik=0
licznik2=0
licznik3=0
for x in dane:
    licznik+=1
    licznik2+=len(x.split())
    licznik3+=len(x.strip())

    print(x.split())
    

print('Linie:',licznik, 'Słowa:',licznik2, 'Znaki:',licznik3)