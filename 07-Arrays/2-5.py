#nwm jak
# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
   return len(seats)*len(seats[0])

def seats_available(seats):
   suma1=0
   for rzad in seats:
      for x in rzad:
         if x=='A':
            suma1+=1
   return suma1

def seats_booked(seats):
   suma2=0
   for rzad in seats:
      for x in rzad:
         if x=='B':
            suma2+=1
   return suma2

def seat_status(seats, row, place):
   if seats[row - 1][place - 1]=="A":
    return "Available"
   return "Booked"

print('CINEMA INFORMATION TABLE')
print('Total seats:',seats_total(cinema_seats))
print('Seats available:',seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:',seat_status(cinema_seats,1,1))
print('Seat in row 5, place 5:',seat_status(cinema_seats,5,5))
print('Seat in row 3, place 5:',seat_status(cinema_seats,3,5))