# Price list
prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}

# Shopping cart with quantities
cart = {'juice': 3, 'bread': 1, 'milk': 2}

# Calculate total cost

suma=0
suma+=cart['juice']*prices['juice']
suma+=cart['bread']*prices['bread']
suma+=cart['milk']*prices['milk']

print(suma)

suma2=0
for x,y in cart.items():
     suma2+=cart[x]*prices[x]

print(suma2)