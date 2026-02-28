# core/body_metrics.py

def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate BMI using weight (kg) and height (meters)
    """
    if height_m <= 0:
        return 0.0

    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def bmi_category(bmi: float) -> str:
    """
    WHO standard BMI categories (accurate boundary handling)
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.99:
        return "Normal Weight"
    elif 25.0 <= bmi <= 29.99:
        return "Overweight"
    elif 30.0 <= bmi <= 34.99:
        return "Obese (Class I)"
    elif 35.0 <= bmi <= 39.99:
        return "Obese (Class II)"
    else:
        return "Obese (Class III)"


def ideal_weight_range(height_m: float) -> tuple:
    """
    Calculate ideal (Normal BMI) weight range for given height
    Based on BMI range: 18.5 – 24.99
    """
    if height_m <= 0:
        return (0.0, 0.0)

    min_weight = 18.5 * (height_m ** 2)
    max_weight = 24.99 * (height_m ** 2)

    return round(min_weight, 1), round(max_weight, 1)


def calculate_bmr(weight_kg: float, height_m: float, age: int, gender: str) -> float:
    """
    Calculate BMR using Mifflin-St Jeor Equation
    """
    height_cm = height_m * 100

    if gender.lower() == "male":
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    else:
        # female / other defaults to female formula
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

    return round(bmr, 2)
def goal_based_calories(
    tdee: float,
    goal: str
) -> dict:
    """
    Adjust calories based on user goal
    """

    if goal == "Lose Fat":
        deficit = 500
        target = tdee - deficit
        strategy = "Fat loss with muscle preservation"

    elif goal == "Lose Weight":
        deficit = 700
        target = tdee - deficit
        strategy = "Overall weight loss"

    elif goal == "Gain Weight":
        surplus = 400
        target = tdee + surplus
        strategy = "Healthy weight gain"

    elif goal == "Gain Muscle":
        surplus = 300
        target = tdee + surplus
        strategy = "Lean muscle gain"

    else:  # Maintain
        deficit = 0
        target = tdee
        strategy = "Weight maintenance"

    return {
        "target_calories": round(target, 2),
        "strategy": strategy
    }

