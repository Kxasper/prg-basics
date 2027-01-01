from functools import reduce
numbers = [2,4,6,3,7,5]
parzyste=list(filter(lambda x:x%2==0,numbers))
sumuj_liste = reduce(lambda x, y: x + y, parzyste)
print(sumuj_liste)