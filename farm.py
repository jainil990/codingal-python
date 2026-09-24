field1=120
field2=85
field3=90
field4=100
field5=95
total=field1 + field2 + field3 + field4 + field5
print("Total yield from all fields:", total)
average=total/5
print("Average yield per field:", average)
price_per_kg=5
earnings=total * price_per_kg
print("total earnings   :Rs", earnings)
bags=earnings//25
print("Number of bags packed:", bags)
leftover_grain=earnings%25
print("Leftover grain in kg:", leftover_grain)
last_year_yield=500
print("better yield than last year:", total > last_year_yield)
print("same as last year yield:", total == last_year_yield)
print("worse yield than last year:", total < last_year_yield)
total+=30
print("after bonus crop yield:", total)
total-=15
print("seed reserve deduction:", total)
bags=total//25
print("Number of final bags packed after bonus and deduction:", bags)