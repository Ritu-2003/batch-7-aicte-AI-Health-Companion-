from core.gemini_client import generate_text
from core.calorie_engine import calculate_calories


def format_diet_plan(text: str) -> str:
    if not text:
        return ""

    replacements = {
        "Day ": "\n\n## Day ",
        "Breakfast:": "\n\n**Breakfast:**",
        "Mid-Morning Snack:": "\n\n**Mid-Morning Snack:**",
        "Lunch:": "\n\n**Lunch:**",
        "Evening Snack:": "\n\n**Evening Snack:**",
        "Dinner:": "\n\n**Dinner:**",
        "Estimated Calories:": "\n\n**Estimated Calories:**",
        "Why this day works:": "\n\n**Why this day works:**",
        "Food Alternatives:": "\n\n**Food Alternatives:**",
        "Daily Calorie Target:": "\n\n### 🔥 Daily Calorie Target",
        "Weekly Goal:": "\n\n### 🎯 Weekly Goal",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.strip()


def generate_diet_plan(health_profile: dict) -> str:
    """
    Smart goal-based diet plan with:
    - Auto calorie calculation
    - Weekly goal
    - Food alternatives
    """

    calorie_data = calculate_calories(
        bmr=health_profile.get("bmr"),
        activity_level=health_profile.get("activity_level"),
        goal=health_profile.get("primary_goal"),
    )

    daily_target = calorie_data["target"]
    goal_type = calorie_data["type"]

    prompt = f"""
You are a certified clinical nutritionist & dietician.

STRICT FORMAT RULES:
- Every heading MUST start on a new line
- Use EXACT headings only (no extra text)

USER PROFILE:
Age: {health_profile.get("age")}
Gender: {health_profile.get("gender")}
BMI: {health_profile.get("bmi")}
BMI Category: {health_profile.get("bmi_category")}
BMR: {health_profile.get("bmr")} kcal/day
Activity Level: {health_profile.get("activity_level")}
Primary Goal: {health_profile.get("primary_goal")}

Daily Calorie Target:
{daily_target} kcal/day ({goal_type})

DIET RULES:
- Vegetarian Indian diet
- Protein & fiber focused
- Hormone friendly foods
- Sustainable & safe
- No crash dieting

OUTPUT FORMAT (STRICT):

Weekly Goal:

Day 1:
Breakfast:
Food Alternatives:
Mid-Morning Snack:
Food Alternatives:
Lunch:
Food Alternatives:
Evening Snack:
Food Alternatives:
Dinner:
Food Alternatives:
Estimated Calories:
Why this day works:

Repeat SAME format for Day 1 to Day 7.

Food Alternatives Rules:
- Give 2–3 simple Indian options
- Household foods only
- Similar calorie range
"""

    raw_plan = generate_text(prompt)
    return format_diet_plan(raw_plan)
