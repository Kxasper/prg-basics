def f(array):
    import re
    patern="^[a-z0-9_]{4,12}$"
    licznik=0
    for x in array:
        if re.match(patern,x)!=None:
            licznik+=1
    return licznik

print(f(["uek", "water_7_x", "anna.may", "a_b_c_d_e_f"]))