class Bank:
    def __init__(self, bank_no):
        self.balance=0
        self.bank_no=bank_no
    def wplata(self, pieniadze):
        self.balance+=pieniadze
    def wyplata(self, pieniadze):
        if self.balance>=pieniadze:
            self.balance-=pieniadze
        else:
            print("Insufficient funds on the account")
    def show_status(self):
        print("Bank Account No:",self.bank_no)
        print("Balance:",self.balance)

def main():
    konto=Bank("12 3456 5555 9090 1111 0000 7722")
    konto.show_status()
    konto.wplata(25.30)
    konto.show_status()
    konto.wyplata(31.70)
    konto.show_status()
    konto.wyplata(14)
    konto.show_status()

if __name__=="__main__":
    main()
