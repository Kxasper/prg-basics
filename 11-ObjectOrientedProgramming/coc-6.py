class Phone():
    def __init__(self, uzytkownik, model, cena):
        self.uzytkownik=uzytkownik
        self.wlaczony=False
        self.model=model
        self.cena=cena
        self.aplikacje=[]
        
    def wl(self):
        self.wlaczony=True
        print("Włączono Telefon")
    
    def cl(self):
        self.wlaczony=False
        print("Wyłączono Telefon")
    
    def dodaj_aplikacje(self, nazwa):
        self.aplikacje.append(nazwa)
        print(f"Dodano nową aplikacje: {nazwa}")

    def pokaz_informacje(self):
        for x in self.aplikacje:
            print(f"-{x}")
        print("Cena telefonu to", self.cena)

def main():
    kasper=Phone('Kasper','Iphone 13', 3400)
    kasper.wl()
    kasper.dodaj_aplikacje("Facebook")
    kasper.dodaj_aplikacje("Instagram")
    kasper.dodaj_aplikacje("X")
    kasper.pokaz_informacje()
    kasper.cl()

if __name__=='__main__':
    main()