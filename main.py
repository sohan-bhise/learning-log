
from meal_functions import Functions

meal = []

while True:
    name = input(
        "What type of meal did you have? "
        "(Breakfast, Lunch, Snacks, Dinner): "
    )

    food = input("What food did you have? ")

    try:
        calories = int(input("How many calories did you have? "))

        if calories < 0:
            print("Calories cannot be negative.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    Functions.add_meal(meal, name, food, calories)

    choice = input(
        "Do you want to add another meal? (yes/no): "
    ).lower()

    if choice != "yes":
        break


print("\nRegistered Meals:")

for i in meal:
    print(i)

print("\nTotal Calories:", Functions.count_calories(meal))
