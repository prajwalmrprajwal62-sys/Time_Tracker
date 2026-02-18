from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    wake_time :str 
    sleep_time :str

class TimeLogCreate(BaseModel):
    user_id:int
    activity:str
    start_time:datetime
    end_time:datetime    