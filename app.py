import streamlit as st
from PIL import Image
import tempfile

# ---------- CORE IMPORTS ----------
from core.calorie_engine import calculate_calories, weight_timeline
from core.body_metrics import (
    calculate_bmi,
    bmi_category,
    calculate_bmr,
    ideal_weight_range
)

from core.food_analyzer import analyze_food_image
from core.health_insights import get_health_insight
from core.diet_planner import generate_diet_plan
from core.workout_planner import generate_workout_plan

from core.weekly_checkin import generate_weekly_checkin_response
from core.craving_ai import handle_cravings
from core.food_swap_ai import generate_food_swap

from utils.pdf_generator import generate_diet_pdf, generate_workout_pdf


# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI Health Companion",
    page_icon="🥗",
    layout="wide"
)

# ---------- SESSION STATE ----------
if "health_profile" not in st.session_state:
    st.session_state.health_profile = {
        "name": "",
        "age": 22,
        "gender": "Female",
        "height_feet": 5,
        "height_inches": 0,
        "weight": 60.0,
        "target_weight": 55.0,
        "activity_level": "Beginner",
        "workout_place": "Home",
        "workout_types": [],
        "primary_goal": "Lose Fat",
        "focus_areas": [],
        "conditions": "",
        "preferences": "Vegetarian",
        "restrictions": ""
    }

hp = st.session_state.health_profile


# ================= SIDEBAR =================
st.sidebar.title("🧠 Personal Health Details")

hp["name"] = st.sidebar.text_input("Name", hp["name"])
hp["age"] = st.sidebar.number_input("Age", 1, 120, hp["age"])
hp["gender"] = st.sidebar.selectbox("Gender", ["Female", "Male", "Other"])
hp["activity_level"] = st.sidebar.selectbox(
    "Fitness Level", ["Beginner", "Intermediate", "Advanced"]
)

st.sidebar.markdown("### 📏 Height")
hp["height_feet"] = st.sidebar.number_input("Feet", 3, 8, hp["height_feet"])
hp["height_inches"] = st.sidebar.number_input("Inches", 0, 11, hp["height_inches"])

st.sidebar.markdown("### ⚖️ Weight")
hp["weight"] = st.sidebar.number_input("Current Weight (kg)", 20.0, 300.0, hp["weight"])
hp["target_weight"] = st.sidebar.number_input("Target Weight (kg)", 20.0, 300.0, hp["target_weight"])

hp["primary_goal"] = st.sidebar.selectbox(
    "Primary Goal",
    ["Lose Fat", "Lose Weight", "Gain Weight", "Gain Muscle", "Maintain Weight"]
)

hp["workout_place"] = st.sidebar.selectbox("Workout Place", ["Home", "Gym"])
hp["workout_types"] = st.sidebar.multiselect(
    "Workout Types",
    ["HIIT", "Yoga", "Cardio", "Strength Training", "Pilates", "Walking"]
)

# ---------- BODY METRICS ----------
height_m = (hp["height_feet"] * 0.3048) + (hp["height_inches"] * 0.0254)

if height_m > 0:
    bmi = calculate_bmi(hp["weight"], height_m)
    bmr = calculate_bmr(hp["weight"], height_m, hp["age"], hp["gender"])
    category = bmi_category(bmi)
    min_w, max_w = ideal_weight_range(height_m)

    hp["bmi"] = bmi
    hp["bmr"] = bmr
    hp["bmi_category"] = category

    st.sidebar.success(f"BMI: {bmi}")
    st.sidebar.info(f"Category: {category}")
    st.sidebar.warning(f"BMR: {bmr} kcal/day")
    st.sidebar.markdown(f"Normal Weight: {min_w} – {max_w} kg")

# ---------- CALORIE ENGINE ----------
cal_data = calculate_calories(
    bmr=hp["bmr"],
    activity_level=hp["activity_level"],
    goal=hp["primary_goal"]
)

timeline = weight_timeline(
    hp["weight"],
    hp["target_weight"],
    hp["primary_goal"]
)

st.sidebar.markdown("### 🔥 Smart Calories")
st.sidebar.success(f"Maintenance: {cal_data['maintenance']} kcal")
st.sidebar.warning(f"Target: {cal_data['target']} kcal")
st.sidebar.info(f"Mode: {cal_data['type']}")

if timeline["weeks_required"] > 0:
    st.sidebar.markdown(
        f"📆 {timeline['weeks_required']} weeks | "
        f"{timeline['weekly_change']} kg/week"
    )


# ================= MAIN UI =================
st.title("🥗 AI Health Companion")
st.caption("Diet • Workout • Food Scan • AI Coaching")

tabs = st.tabs([
    "📸 Food Scan",
    "🧠 Health Q&A",
    "🥗 Diet Plan",
    "🏋️ Workout Plan",
    "📅 Weekly Check-in",
    "🍫 Craving AI",
    "🔁 Food Swap AI"
])

# ---------- TAB 1: FOOD SCAN ----------
with tabs[0]:
    img = st.file_uploader("Upload food image", ["jpg", "jpeg", "png"])
    if img:
        image = Image.open(img)
        st.image(image, use_column_width=True)

        if st.button("Analyze Food"):
            st.markdown(analyze_food_image(image))


# ---------- TAB 2: HEALTH Q&A ----------
with tabs[1]:
    q = st.text_area("Ask health or nutrition question")
    if st.button("Get Answer"):
        st.markdown(get_health_insight(q, hp))


# ---------- TAB 3: DIET PLAN ----------
with tabs[2]:
    if st.button("Generate Diet Plan"):
        plan = generate_diet_plan(hp)
        st.markdown(plan, unsafe_allow_html=True)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            generate_diet_pdf(tmp.name, hp, plan)
            with open(tmp.name, "rb") as f:
                st.download_button("Download Diet PDF", f, "diet_plan.pdf")


# ---------- TAB 4: WORKOUT PLAN ----------
with tabs[3]:
    if st.button("Generate Workout Plan"):
        workout = generate_workout_plan(hp)
        st.markdown(workout, unsafe_allow_html=True)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            generate_workout_pdf(tmp.name, hp, workout)
            with open(tmp.name, "rb") as f:
                st.download_button("Download Workout PDF", f, "workout_plan.pdf")


# ---------- TAB 5: WEEKLY CHECK-IN ----------
with tabs[4]:
    diet = st.selectbox("Diet Followed?", ["Yes", "Mostly", "No"])
    workout = st.selectbox("Workout Done?", ["Yes", "Some Days", "No"])
    cravings = st.text_input("Cravings this week")
    energy = st.slider("Energy Level", 1, 10, 5)
    weight_change = st.number_input("Weight Change (kg)", -5.0, 5.0, 0.0)

    if st.button("Get Weekly Feedback"):
        checkin = {
            "diet_followed": diet,
            "workout_done": workout,
            "cravings": cravings,
            "energy": energy,
            "weight_change": weight_change
        }
        st.markdown(generate_weekly_checkin_response(hp, checkin))


# ---------- TAB 6: CRAVING AI ----------
with tabs[5]:
    craving = st.text_input("What are you craving?")
    if st.button("Fix My Craving"):
        st.markdown(handle_cravings(craving, hp["primary_goal"]))


# ---------- TAB 7: FOOD SWAP AI ----------
with tabs[6]:
    food = st.text_input("Food you want to avoid")
    if st.button("Suggest Food Swap"):
        st.markdown(generate_food_swap(food, hp["primary_goal"]))
