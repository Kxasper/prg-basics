class C:
    def __init__(self, tablica):
        self.tablica=tablica
    def m(self, n):
        suma_w_pierwszej=0
        for x in self.tablica: 
            if x[0]>0 and x[1]>0:
                suma_w_pierwszej+=1
        return suma_w_pierwszej>=n

obj = C([[2, 3], [1, 8], [-6, 4], [3, -7]])
print(obj.m(2))  
print(obj.m(3))  