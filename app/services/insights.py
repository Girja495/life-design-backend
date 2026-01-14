from datetime import datetime, timedelta

def consistency_index(activities):
    if not activities:
        return 0.0

    dates = sorted({a.timestamp.date() for a in activities})
    streak = 1
    max_streak = 1

    for i in range(1, len(dates)):
        if dates[i] == dates[i - 1] + timedelta(days=1):
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1

    return max_streak / len(dates)

def health_threshold_warning(activities):
    one_week_ago = datetime.utcnow() - timedelta(days=7)
    total_health = 0

    for a in activities:
        if a.activity_type.lower() == "health" and a.timestamp >= one_week_ago:
            total_health += a.value

    return total_health < 150

def recommendation_engine(activities):
    learning = 0
    health = 0

    for a in activities:
        if a.activity_type.lower() == "learning":
            learning += a.value
        if a.activity_type.lower() == "health":
            health += a.value

    if learning > 300 and health < 150:
        return "You should rebalance your growth plan."

    return None
