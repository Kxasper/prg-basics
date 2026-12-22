class Ebook:
    def __init__(self, title, autor, no_pages):
        self.title=title
        self.autor=autor
        self.no_pages=no_pages
        self.currently_page=1
        self.open=False
    def if_open(self):
        self.open=True
        print("Otworzono książkę")
    def if_close(self):
        self.open=False
        print("Zamknięto książkę")
    def show_status(self):
        print(self.title, self.autor, self.no_pages, self.currently_page)
    def next(self):
        if self.currently_page<self.no_pages and self.open==True:
            self.currently_page+=1
    def cofnij(self):
        if self.currently_page>1 and self.open==True:
            self.currently_page-=1

def main():
    ksiazka=Ebook("Mudryk to goat","Kasper",515)
    ksiazka.if_open()
    ksiazka.show_status()
    ksiazka.next()
    ksiazka.next()
    ksiazka.next()
    ksiazka.next()
    ksiazka.cofnij()
    ksiazka.show_status()
    ksiazka.if_close()
    ksiazka.next()
    ksiazka.next()
    ksiazka.next()
    ksiazka.show_status()

if __name__=="__main__":
    main()

        