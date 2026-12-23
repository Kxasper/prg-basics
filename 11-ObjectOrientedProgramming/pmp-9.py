class C:
    def __init__(self,imie,nazwisko,wiek,staz):
        self.imie=imie
        self.nazwisko=nazwisko
        self.wiek=wiek
        self.staz=staz
    def __str__(self):
        text=''
        text+=self.nazwisko
        text+=self.imie[0]
        text+=str(self.staz)
        if self.wiek>=18:
            return text.upper()
        else:
            return text.lower()


print(C("Anna","May",17,7))
print(C("George","Brown",21,4))