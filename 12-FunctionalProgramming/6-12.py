klasyfikacja=[
{"country":"Denmark","gold":2,"silver":4,"bronze":6},
{"country":"Finland","gold":5,"silver":0,"bronze":4},
{"country":"USA","gold":12,"silver":5,"bronze":11},
{"country":"Peru","gold":0,"silver":1,"bronze":7},
]
suma=list(filter(lambda x: (x['gold']+x['silver']+x['bronze'])>=10, klasyfikacja))
print("COUNTRIES WITH AT LEAST 10 MEDALS")
for s in suma:
    print(f"{s['country']}: {s['gold']},{s['silver']},{s['bronze']}")