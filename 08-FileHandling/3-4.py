import re
with open("08-FileHandling/report.txt", encoding="utf-8") as file:
    teskt=file.read()
    wzorzec=r"€(\d+)"
    liczby=re.findall(wzorzec,teskt)
    suma=0
    for x in liczby:
        x=int(x)
        suma+=x
    print(suma)