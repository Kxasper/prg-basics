import myarrays

array = [7, 3, 8, 5, 2]

print('Numbers:', ','.join(str(x) for x in array))
print('Second largest number:', myarrays.drugi_najwiekszy(array))
print('Median:', myarrays.mediana(array))
print('Smallest and largest number:', ','.join(str(x) for x in myarrays.naj_najm(array)))
print('Numbers as a string:', myarrays.strings(array))