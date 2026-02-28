from core.gemini_client import generate_text


def generate_food_swap(food_item: str, goal: str) -> str:
    prompt = f"""
You are a nutrition expert.

User does not want to eat: {food_item}
User Goal: {goal}

TASK:
Suggest 3 Indian food alternatives with:
- Similar calories
- Similar protein
- Easy household foods

FORMAT:
Food Swap Options:
1.
2.
3.
"""

    return generate_text(prompt)
