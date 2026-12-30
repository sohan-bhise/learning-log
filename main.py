
meal = []


def add_meal(name, food, calories):
    meal_eaten = {
        "type": name,
        "food": food,
        "calories": calories
    }
    meal.append(meal_eaten)


def count_calories(meal_list):
    calories = 0

    for i in meal_list:
        calories += i["calories"]

    return calories


while True:
    name = input("What type of meal did you have? (Breakfast, Lunch, Snacks, Dinner): ")
    food = input("What food did you have? ")

    try:
        calories = int(input("How many calories did you have? "))

        if calories < 0:
            print("Calories cannot be negative.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    add_meal(name, food, calories)

    choice = input("Do you want to add another meal? (yes/no): ").lower()

    if choice != "yes":
        break


print("\nRegistered Meals:")

for i in meal:
    print(i)

print("\nTotal Calories:", count_calories(meal))
