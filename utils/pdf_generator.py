from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch


def _draw_multiline(c, text, x, y, max_width):
    for line in text.split("\n"):
        c.drawString(x, y, line)
        y -= 14
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 11)
            y = 800
    return y


def generate_diet_pdf(file_path, profile, diet_text):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, height - 40, "7-Day Personalized Diet Plan")

    c.setFont("Helvetica", 11)
    y = height - 90

    summary = f"""
Name: {profile.get('name')}
Age: {profile.get('age')}
Gender: {profile.get('gender')}
BMI: {profile.get('bmi')}
Category: {profile.get('bmi_category')}
Goal: {profile.get('goals')}
Food Preference: {profile.get('preferences')}
"""

    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Profile Summary")
    y -= 20

    c.setFont("Helvetica", 11)
    y = _draw_multiline(c, summary.strip(), 40, y, width)

    c.setFont("Helvetica-Bold", 13)
    c.drawString(40, y - 10, "Diet Chart (AI Generated)")
    y -= 30

    c.setFont("Helvetica", 11)
    _draw_multiline(c, diet_text, 40, y, width)

    c.save()


def generate_workout_pdf(file_path, profile, workout_text):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, height - 40, "Workout & Calorie Burn Plan")

    c.setFont("Helvetica", 11)
    y = height - 90

    summary = f"""
Name: {profile.get('name')}
Age: {profile.get('age')}
BMI: {profile.get('bmi')}
Category: {profile.get('bmi_category')}
Workout Type: {profile.get('workout_place')}
Workout Style: {', '.join(profile.get('workout_types', []))}
Focus Areas: {', '.join(profile.get('focus_areas', []))}
"""

    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Body & Fitness Summary")
    y -= 20

    c.setFont("Helvetica", 11)
    y = _draw_multiline(c, summary.strip(), 40, y, width)

    c.setFont("Helvetica-Bold", 13)
    c.drawString(40, y - 10, "Workout Plan & Calories Burn")
    y -= 30

    c.setFont("Helvetica", 11)
    _draw_multiline(c, workout_text, 40, y, width)

    c.save()
