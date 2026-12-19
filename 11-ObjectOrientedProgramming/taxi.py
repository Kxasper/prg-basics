class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km # value in € (e.g. €2)
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km
    
    def print_receipt(self):
        print(self.distance)
        print(self.rate_per_km)
        print(self.fare)






def main():
    zawodnik1=TaxiRide(2)
    zawodnik2=TaxiRide(3)
    zawodnik1.calculate_fare(12)
    zawodnik2.calculate_fare(17)
    zawodnik1.print_receipt()
    zawodnik2.print_receipt()


if __name__ == "__main__":
    main()
