temperatury={"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}
pozytywne_temp=list(filter(lambda x: temperatury[x]>0,temperatury))
print(" ".join(pozytywne_temp))