ostatnie=[508,500,512,499,492,511,503,476,501,509]
# for x in ostatnie:
#     print(round((500/x)*100-100,2))
def procent(x):
    return round((x/500)*100-100,2)
nieprawidlowe=list(filter(lambda x: procent(x)>2 or procent(x)<-2,ostatnie))
print(nieprawidlowe)
niepoprawny_procent=(len(nieprawidlowe)/len(ostatnie))*100
print(niepoprawny_procent)