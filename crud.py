from sqlalchemy.orm import Session
from models import User, TimeLog
from datetime import datetime


def create_user(db: Session, user):
    db_user = User(
        name=user.name,
        wake_time=user.wake_time,
        sleep_time=user.sleep_time,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def classify_activity(activity: str) -> str:
    activity = activity.lower()
    if activity in ["study", "coding", "reading", "writing"]:
        return "Deep Work"
    if activity in ["instagram", "youtube", "game"]:
        return "Dopamine"
    if activity in ["sleep"]:
        return "Good Rest"
    if activity in ["chatting", "whatsapp"]:
        return "Social"
    return "Other"


def create_time_log(db: Session, log):
    duration = int((log.end_time - log.start_time).total_seconds() / 60)
    category = classify_activity(log.activity)

    db_log = TimeLog(
        user_id=log.user_id,
        activity=log.activity,
        category=category,
        start_time=log.start_time,
        end_time=log.end_time,
        duration_minutes=duration,
    )

    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log
