from core.gemini_client import generate_text


def handle_cravings(craving_type: str, goal: str) -> str:
    prompt = f"""
You are a behavior + nutrition expert.

Craving Type: {craving_type}
User Goal: {goal}

TASK:
1. Explain why this craving happens
2. Give 2 healthy food fixes (Indian)
3. Give 1 mental trick to control it
4. Warn what NOT to eat

Tone: Supportive, non-judgmental
"""

    return generate_text(prompt)
