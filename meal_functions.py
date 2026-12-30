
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