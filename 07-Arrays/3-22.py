#chyba nie dokonca
def rand_elem(array):
    import random
    losowy=random.randint(0,len(array)-1)
    return array[losowy]

print(rand_elem([1,3,5,2,4]))
