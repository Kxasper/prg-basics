def f(subjects):
    najlepszy_przedmiot=""
    najwyzsza_srednia=-1
    for przedmiot, oceny in subjects.items():
        srednia=sum(oceny)/len(oceny)
        if srednia>najwyzsza_srednia:
            najwyzsza_srednia,najlepszy_przedmiot=srednia,przedmiot
    return najlepszy_przedmiot

print(f({"math":[5,5], "geo":[3,4], "comp":[4,4]}))