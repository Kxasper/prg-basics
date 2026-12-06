#100
numer = int(input("Number: "))
tablica=[15,38,7,23,14]
def occurs(number,array):
    if number in array:
        return True
    else: return False

print('Number: ',numer)
print('Array: ',*tablica)
if occurs(numer,tablica):
    print('Result: number', numer, "appears in the array")
else:
    print('Result: number', numer, "does not appear in the array")

