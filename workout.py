def generate_workout(user):
    goal = user["goal"]

    if goal == "fat_loss":
        return ["Jumping Jacks", "Burpees", "Plank", "Mountain Climbers"]

    elif goal == "muscle_gain":
        return ["Squats", "Push-ups", "Deadlifts", "Bench Press"]

    return ["Walking", "Stretching"]