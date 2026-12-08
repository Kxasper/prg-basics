#100
def czy_a_to_b(array1,array2):
    for x in array1:
        if x not in array1:
            return False
    return True


print(czy_a_to_b([1,2],[6,7,5,6,1,2]))