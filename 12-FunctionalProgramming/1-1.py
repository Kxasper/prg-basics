import statistics
###
# Calculates arithmetic mean of two integer numbers
#
def mean(x,y):
   srednia=(int(x)+int(y))/2
   return srednia

# takes two numbers from keyboard
n1 = input("Podaj n1:")
n2 = input("Podaj n2:")

# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')