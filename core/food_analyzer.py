# core/food_analyzer.py

from core.gemini_client import generate_with_image
from prompts.prompt_templates import FOOD_ANALYSIS_PROMPT

def analyze_food_image(image):
    prompt = FOOD_ANALYSIS_PROMPT
    response = generate_with_image(prompt, image)
    return response
