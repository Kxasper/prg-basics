def f(first_letter, last_letter):
    slowa=[]
    with open('10-Test2/data.txt', encoding='utf-8') as f:
        for line in f:       
            slowa.append(line.strip('').split())
    licznik=0
    for x in slowa:
        for y in x:
            y = y.strip('.,;:!?"()')
            if y[0].lower()==first_letter and y[-1].lower()==last_letter:
                licznik+=1
    return licznik

print(f('c','l'))