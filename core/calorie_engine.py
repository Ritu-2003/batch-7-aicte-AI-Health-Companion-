# core/calorie_engine.py


def activity_multiplier(level: str) -> float:
    """
    Returns activity multiplier based on fitness level
    """
    if not level:
        return 1.2

    return {
        "beginner": 1.2,
        "intermediate": 1.4,
        "advanced": 1.6
    }.get(level.lower(), 1.2)


def calculate_calories(bmr: float, activity_level: str, goal: str) -> dict:
    """
    Calculates:
    - Maintenance calories
    - Target calories (deficit / surplus / maintenance)
    - Change type
    """

    # 🛡️ Safety checks
    if not isinstance(bmr, (int, float)) or bmr <= 0:
        return {
            "maintenance": 0,
            "target": 0,
            "type": "Unknown"
        }

    maintenance = round(bmr * activity_multiplier(activity_level))
    goal_lower = (goal or "").lower()

    # 🎯 Goal-based calorie logic
    if "lose" in goal_lower or "fat" in goal_lower:
        target = maintenance - 500
        change_type = "Calorie Deficit"

    elif "gain" in goal_lower or "muscle" in goal_lower:
        target = maintenance + 300
        change_type = "Calorie Surplus"

    else:
        target = maintenance
        change_type = "Maintenance"

    # 🚑 Medical safety floor
    if target < 1200:
        target = 1200

    return {
        "maintenance": maintenance,
        "target": target,
        "type": change_type
    }


def weight_timeline(current_weight: float, target_weight: float, goal: str) -> dict:
    """
    Predicts safe & realistic weight change timeline
    """

    # 🛡️ Safety checks
    if (
        not isinstance(current_weight, (int, float)) or
        not isinstance(target_weight, (int, float)) or
        current_weight <= 0 or
        target_weight <= 0
    ):
        return {
            "weekly_change": 0,
            "weeks_required": 0
        }

    diff = abs(current_weight - target_weight)
    goal_lower = (goal or "").lower()

    if "lose" in goal_lower or "fat" in goal_lower:
        weekly_change = 0.5   # kg/week (safe fat loss)

    elif "gain" in goal_lower or "muscle" in goal_lower:
        weekly_change = 0.4   # kg/week (lean muscle gain)

    else:
        weekly_change = 0

    weeks_required = round(diff / weekly_change) if weekly_change > 0 else 0

    return {
        "weekly_change": weekly_change,
        "weeks_required": weeks_required
    }
