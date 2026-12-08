paragraph = "cat dog mouse cat rat cat mouse"
liczby={}

for x in paragraph.split():
    if x in liczby:
        liczby[x]+=1
    else:
        liczby[x]=1

for x,y in liczby.items():
    print(x,y)