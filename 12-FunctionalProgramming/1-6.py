avg_speed=lambda distance,hours,minutes: round((distance/(hours*60+minutes))*60,1)

print(avg_speed(70,1,23))