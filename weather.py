temperature=int(input("Enter the temperature in Celsius: "))
if temperature < 20:
    outfit="jacket"
    print("It's cold outside. You should wear a", outfit)
else:
    outfit="t-shirt"
    print("It's warm outside. You should wear a", outfit)
is_raining=input("Is it raining outside? (yes/no): ")
if is_raining=="yes":
    print("bring an umbrella")
    wind_speed=int(input("Enter the wind speed in km/h: "))
if wind_speed > 30:
    print("it is windy outside. wear a", outfit)
else:
    print("it is not windy outside. wear a", outfit)
has_puddles=input("are there puddles on the ground? ( yes/ no)")
if has_puddles=="yes":
    shoes="boots"
    print("wear", shoes)
    print("ground is wet")
else:
    shoes="sneakers"
    print("wear", shoes)
    print("ground is dry")
print("weather check complete")
print("temperature:", temperature, "C")
print("is raining:", is_raining)
print("wind speed:", wind_speed, "km/h")
print("has puddles:", has_puddles)
print("outfit:", outfit)
print("shoes:", shoes)

       
        