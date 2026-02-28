# core/workout_planner.py

from core.gemini_client import generate_text


def format_workout_output(text: str) -> str:
    """
    Clean markdown formatting so workout plan renders properly in Streamlit
    """
    if not text:
        return ""

    replacements = {
        "Day ": "\n\n## Day ",
        "Warm-up:": "\n\n**Warm-up:**",
        "Workout:": "\n\n**Workout:**",
        "Main Workout:": "\n\n**Main Workout:**",
        "Cool-down:": "\n\n**Cool-down:**",
        "Why this day works:": "\n\n**Why this day works:**",
        "Rest Day": "\n\n## Rest Day",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.strip()


def generate_workout_plan(health_profile: dict) -> str:
    """
    Generate a goal-aware, BMI-safe, personalized 7-day workout plan
    """

    prompt = f"""
You are a certified fitness trainer and physiotherapist.

STRICT FORMAT RULES (VERY IMPORTANT):
- Each section must start on a NEW LINE
- Use EXACT headings only:
  Warm-up:
  Workout:
  Cool-down:
  Why this day works:
- Do not add extra headings

User Information:
Age: {health_profile.get("age")}
Gender: {health_profile.get("gender")}
BMI: {health_profile.get("bmi")}
BMI Category: {health_profile.get("bmi_category")}

Primary Fitness Goal:
{health_profile.get("primary_goal")}

Fitness Level:
{health_profile.get("activity_level")}

Workout Location:
{health_profile.get("workout_place")}

Preferred Workout Types:
{", ".join(health_profile.get("workout_types", []))}

Focus Areas:
{", ".join(health_profile.get("focus_areas", []))}

Medical Conditions:
{health_profile.get("conditions")}

WORKOUT RULES:
- Follow primary goal strictly
- Lose Fat / Lose Weight → cardio + strength + fat burning
- Gain Muscle → progressive overload & strength focus
- Maintain Weight → balanced routine
- Beginner-safe if BMI is high
- Joint-friendly exercises
- Mention reps, sets, duration
- Include rest days if required
- Avoid risky exercises if medical conditions exist

OUTPUT FORMAT (STRICT):

Day 1:
Warm-up:
Workout:
Cool-down:
Why this day works:

Repeat this format for Day 1 to Day 7.
"""

    raw_output = generate_text(prompt)

    # Final formatted workout plan for Streamlit
    return format_workout_output(raw_output)
