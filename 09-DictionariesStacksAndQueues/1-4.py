person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}

print('Name:',person['name'])
print('Hobby:',' '.join([x for x in person['hobby']]),)
for x,y in person.items():
    print(x," ",y)
person["surname"]="Nowak"
person["married"]=False
person["gender"]="male"
person["hobby"].append('bicycle')
person["phone"]["work"]='313131444'
for x,y in person.items():
    print(x,y)