oceny=[3.0,5.0,2.0,3.5,4.0,4.0,3.5,2.0,4.0,2.0]
pozytywne=list(filter(lambda x: x>2.0,oceny))
srednia = sum(pozytywne) / len(pozytywne)
print(f"Arithmetic mean for grades <> 2.0 is {srednia:.2f}")