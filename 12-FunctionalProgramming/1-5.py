def avg_speed(distance,hours,minutes):
    godz_na_min=hours*60
    suma_minut=godz_na_min+minutes
    km_min=distance/suma_minut
    return round(km_min*60,1)

print(avg_speed(70,1,23))