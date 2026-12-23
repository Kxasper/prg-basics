class Satystyka:
    def __init__(self,tablica):
        self.tablica=tablica
        self.najwieksza=0
        self.najmniejsza=0
    def dodaj(self, dane):
        self.tablica.append(dane)
    def wypisz(self):
            print(self.tablica)
    def najw(self):
        self.najwieksza=max(self.tablica)
        print(self.najwieksza)
    def najm(self):
        self.najmniejsza=min(self.tablica)
        print(self.najmniejsza)
    def srednia_arytmetyczna(self):
        suma=0
        for x in self.tablica:
            suma+=x
        print(suma/len(self.tablica))
    def mediana(self):
        posortowana=sorted(self.tablica)
        n=len(posortowana)
        srodek=n//2
        if n%2==1:
            print(posortowana[srodek])
        else:
            print((posortowana[srodek-1]+posortowana[srodek])/2)

def main():
    tablica1=Satystyka([12, 37, 6, 9, 17 ])
    tablica1.wypisz()
    tablica1.najm()
    tablica1.najw()
    tablica1.srednia_arytmetyczna()
    tablica1.mediana()

main()