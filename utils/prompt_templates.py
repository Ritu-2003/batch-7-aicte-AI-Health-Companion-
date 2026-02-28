# utils/prompt_templates.py

def diet_plan_prompt(profile: dict) -> str:
    return f"""
You are a certified Indian nutritionist.

Create a personalized 7-day Indian diet plan.

USER PROFILE:
- Name: {profile.get('name')}
- Age: {profile.get('age')}
- Gender: {profile.get('gender')}
- Height: {profile.get('height')}
- Weight: {profile.get('weight')}
- Target Weight: {profile.get('target_weight')}
- BMI: {profile.get('bmi')}
- BMI Category: {profile.get('bmi_category')}
- Food Preference: {profile.get('preferences')}
- Health Goals: {profile.get('goals')}

INSTRUCTIONS:
1. Daily calorie target.
2. 7-day plan (Breakfast, Lunch, Snack, Dinner).
3. Calories with each meal.
4. Healthy alternatives.
5. Foods to avoid.
6. Expected results in 7 days.
7. Water intake recommendation.

Use simple Indian home food.
"""


def workout_plan_prompt(profile: dict) -> str:
    return f"""
You are a certified fitness trainer.

Create a personalized 7-day workout plan.

USER PROFILE:
- Age: {profile.get('age')}
- Gender: {profile.get('gender')}
- Weight: {profile.get('weight')}
- BMI Category: {profile.get('bmi_category')}
- Workout Place: {profile.get('workout_place')}
- Workout Types: {profile.get('workout_types')}
- Focus Areas: {profile.get('focus_areas')}
- Fitness Level: {profile.get('activity_level')}

INSTRUCTIONS:
1. Warm-up & cool-down.
2. Day-wise exercises.
3. Reps/time.
4. Calories burned.
5. Rest day.
6. Safety tips.
"""


def health_insight_prompt(question: str) -> str:
    return f"""
You are a professional health assistant.

User question:
{question}

Explain in simple language.
Include causes, lifestyle tips & precautions.
Avoid diagnosis.
"""
