price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

for x,y in price_list.items():
    print(x,y)
suma_przed=0
for x in price_list.values():
    suma_przed+=x
for x in price_list:
    price_list[x]=round((price_list[x]*0.9),2)
for x,y in price_list.items():
    print(x,y)
suma_po=0
for x in price_list.values():
    suma_po+=x
print(suma_po)