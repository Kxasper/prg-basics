import random
class Termometr:
    def __init__(self):
        self.temperatura=0
        self.stan_termometra=False
    def wlacz(self):
        self.stan_termometra=True
        print("Włączono termometr")
    def wylacz(self):
        self.stan_termometra=False
        print("Wyłączono termometr")
    def losowanie_temperatury(self):
        self.temperatura=round(random.uniform(34.00,42.00),2)
    def show_temperature(self):
        if self.temperatura>=37.0 and self.temperatura<41.00:
            print(self.temperatura, "(fever)")
        elif self.temperatura>=41.00:
            print(self.temperatura, "(CRITICAL TEMPERATURE!!)")
        else:
            print(self.temperatura)


def main():
    czlowiek=Termometr()
    czlowiek.wlacz()
    czlowiek.losowanie_temperatury()
    czlowiek.show_temperature()
    czlowiek.wylacz()


if __name__=="__main__":
    main()