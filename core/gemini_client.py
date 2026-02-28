import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Initialize Gemini model (single instance)
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_text(prompt: str) -> str:
    """
    Generate text-only response from Gemini
    Used for:
    - Health Insights
    - Diet Plan
    - Workout Plan
    """
    response = model.generate_content(prompt)
    return response.text


def generate_with_image(prompt: str, image: Image.Image) -> str:
    """
    Generate response using image + text prompt
    Used for:
    - Food Image Analysis
    """
    response = model.generate_content([prompt, image])
    return response.text
