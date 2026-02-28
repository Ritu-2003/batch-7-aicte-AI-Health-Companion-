from core.gemini_client import generate_text
from utils.prompt_templates import health_insight_prompt


def get_health_insight(user_question: str, health_profile: dict) -> str:
    """
    Generate expert-level health & nutrition insights using AI
    """

    prompt = f"""
You are a certified nutritionist, health expert, and wellness coach.

User Health Profile:
- Goals: {health_profile.get("goals")}
- Existing Conditions: {health_profile.get("conditions")}
- Daily Routine: {health_profile.get("routines")}
- Food Preferences: {health_profile.get("preferences")}
- Dietary Restrictions: {health_profile.get("restrictions")}

User Question:
"{user_question}"

Respond with a detailed, expert-level explanation using the following structure:

1. Understanding the Problem (Science-Based)
- Explain the condition in simple language.
- Include why it happens in the body.

2. Symptoms & Risks
- Common signs
- When it becomes serious

3. Nutrition & Lifestyle Recommendations
- Foods to include
- Foods to avoid
- Daily habits that help

4. Practical Action Plan
- Morning routine
- Meal timing
- Exercise suggestions (if applicable)

5. Important Precautions
- When to consult a doctor
- Warning signs that should not be ignored

Tone:
- Professional, caring, and easy to understand
- Avoid fear-mongering
- Avoid complicated medical terms
"""

    return generate_text(prompt)
