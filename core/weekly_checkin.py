from core.gemini_client import generate_text


def generate_weekly_checkin_response(health_profile: dict, checkin_data: dict) -> str:
    prompt = f"""
You are a strict but supportive AI fitness coach.

USER PROFILE:
Age: {health_profile.get("age")}
Gender: {health_profile.get("gender")}
BMI: {health_profile.get("bmi")}
Goal: {health_profile.get("primary_goal")}

WEEKLY CHECK-IN:
Diet Followed: {checkin_data.get("diet_followed")}
Workout Completed: {checkin_data.get("workout_done")}
Cravings: {checkin_data.get("cravings")}
Energy Level: {checkin_data.get("energy")}
Weight Change: {checkin_data.get("weight_change")} kg

TASK:
1. Give honest feedback
2. Suggest 1 diet improvement
3. Suggest 1 workout tweak
4. Give motivation (short & powerful)

Tone: Friendly but accountable
"""

    return generate_text(prompt)
