#zle
tekst="An apple a day keeps the doctor away"

import mytext

print('Text:', tekst)
print('Number of words:', mytext.ile_liter(tekst))
print('Words from the longest:', ','.join(mytext.posort_wrazy(tekst)))
print('Words ordered alphabetically:', ','.join(mytext.sort_automat(tekst)))