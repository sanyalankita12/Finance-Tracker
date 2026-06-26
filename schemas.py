from pydantic import BaseModel,Field
from datetime import datetime, timezone, timedelta

IST = timezone(timedelta(hours=5, minutes=30))

class Tracker(BaseModel):

    merchant_name:str
    amount:float
    date_time: datetime = Field(default_factory=lambda: datetime.now(IST))

