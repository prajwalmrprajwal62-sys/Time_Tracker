from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud, insights

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="student time tracker")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.post("/log_time")
def log_time(log: schemas.TimeLogCreate, db: Session = Depends(get_db)):
    return crud.create_time_log(db, log)

@app.post("/insights/{user_id}")
def get_insight(user_id: int, db: Session = Depends(get_db)):
    return insights.daily_insight(db, user_id)

