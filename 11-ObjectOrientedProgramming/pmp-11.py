class C:
    def __init__(self,slownik):
        self.slownik=slownik
    def m1(self, s,n):
        self.slownik[s]=n
    def m2(self, s):
        suma=0
        for x in s:
            if x in self.slownik:
                suma+=self.slownik[x]
            else:
                suma+=0
        return suma


obj1=C({"A":120,"D":150,"G":90,"K":110})
obj1.m1("G",130)
print(obj1.m2("GD"))
print(obj1.m2("KEJ"))
