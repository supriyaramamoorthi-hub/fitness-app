from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/result', methods=['POST'])
def result():
    goal = request.form.get("goal")
    level = request.form.get("level")

    weight = request.form.get("weight")
    height = request.form.get("height")

    # ✅ BMI Calculation (handles cm & meters)
    try:
        weight_val = float(weight)
        height_val = float(height)

        # Convert cm → meters if needed
        if height_val > 3:
            height_val = height_val / 100

        if height_val > 0:
            bmi = weight_val / (height_val ** 2)
            bmi_value = f"{bmi:.2f}"
        else:
            bmi_value = "Invalid input"

    except:
        bmi_value = "Invalid input"

    # ✅ BMI Category
    if bmi_value != "Invalid input":
        bmi_num = float(bmi_value)
        if bmi_num < 18.5:
            category = "Underweight"
        elif bmi_num < 25:
            category = "Normal"
        elif bmi_num < 30:
            category = "Overweight"
        else:
            category = "Obese"
    else:
        category = "N/A"

    # ✅ Workout & Diet Logic
    if goal == "fat_loss":
        workout = [
            "Jumping Jacks (3 sets)",
            "Burpees (3 sets)",
            "Plank (30 sec)",
            "Mountain Climbers (3 sets)"
        ]
        diet = [
            "Breakfast: Oats + Fruits",
            "Lunch: Salad + Vegetables",
            "Dinner: Light chapati + curry"
        ]

    elif goal == "muscle_gain":
        workout = [
            "Squats (3 sets)",
            "Push-ups (3 sets)",
            "Deadlifts (3 sets)",
            "Bench Press (3 sets)"
        ]
        diet = [
            "Breakfast: Eggs + Milk",
            "Lunch: Rice + Chicken",
            "Dinner: Chapati + Dal"
        ]

    else:
        workout = ["Walking", "Stretching"]
        diet = ["Balanced Diet"]

    # ✅ Final Output
    output = f"""
BMI: {bmi_value} ({category})

Workout Plan:
- {chr(10).join(workout)}

Meal Plan:
- {chr(10).join(diet)}
"""

    return render_template("result.html", output=output)


if __name__ == "__main__":
    app.run(debug=True)