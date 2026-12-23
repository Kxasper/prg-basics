class Contact_List:
    def __init__(self):
        self.kontakty=[]
    def wprowadz(self, kontakt):
            self.kontakty.append(kontakt)
    def pokaz(self):
         for x in self.kontakty:
              print(x)
   