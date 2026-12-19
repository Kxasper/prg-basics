tablica=[]
import re
try:
    with open("08-FileHandling/pets.txt", encoding='utf-8') as f:
        for line in f:
            tablica.append(line.strip())
            tekst=f.read()
except FileNotFoundError:
    print("Nie znaleziono pliku")

zgodnosc_samoglosek=re.findall("[aeouiyAEOUIY]",tekst)

print(len(zgodnosc_samoglosek))