from sqlalchemy.orm import Session
from models import TimeLog


def daily_insight(db: Session, user_id: int):
    logs = db.query(TimeLog).filter(TimeLog.user_id == user_id).all()
    category_time = {}
    for log in logs:
        category_time[log.category] = category_time.get(log.category, 0) + (log.duration_minutes or 0)

    if not category_time:
        return {"message": "No data yet"}

    worst_category = max(category_time, key=category_time.get)

    return {
        "most_wasted_category": worst_category,
        "time_spent_minutes": category_time[worst_category],
    }