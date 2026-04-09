def generate_meal_plan(user):
    goal = user["goal"]

    if goal == "fat_loss":
        return ["Oats", "Salad", "Grilled Vegetables", "Fruits"]

    elif goal == "muscle_gain":
        return ["Rice", "Eggs", "Chicken", "Milk"]

    return ["Balanced Diet"]