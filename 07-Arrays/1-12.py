#wyglada spoko
categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]


maximum=max(expenses)

for x in range(len(expenses)):
    if maximum==expenses[x]:
        print(f"Najdroższa kategoria to: {categories[x]}, a jej cena to: {expenses[x]}")
