lista=[("Smith","Lucy"),("Jones","Janet"),("Lee","Jerry"),
   ("Jackson","Peter"),("Johnson","Rick"),
   ("Lewis","Terry"),("Clarke","Robin")]

ulozenie=list(map(lambda x: f"{x[0].upper()}, {x[1]}\n",lista))
print("".join(ulozenie)[:-1])