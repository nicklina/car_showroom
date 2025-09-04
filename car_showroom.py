cars_in_the_showroom = [
    ("blue_subaru", "💙"),
    ('red_vw', "❤️"),
    ("green_bugatti", "💚"),
    ("red_ferrari", "🔴"),
    ("yellow_lamboghini", "💛"),
    ("pink_maserati", "🩷"),
    ("white_blue_mustang", "🤍")
]

no_of_cars = len(cars_in_the_showroom)
print("The types of cars in the showroom today:")
for car, emoji in cars_in_the_showroom:
    print(f" - {car} {emoji}")
print(f"\nTotal number of cars 🚘 displayed in this code: {no_of_cars}")
