from pydantic import BaseModel,Field
from datetime import datetime, timezone, timedelta
from typing import Optional
from enum import Enum

IST = timezone(timedelta(hours=5, minutes=30))

class CategoryEnum(str, Enum):
    Food = 'Food'
    Grocery = 'Grocery'
    Transport = 'Transport'
    Shopping = 'Shopping'
    Bills = 'Bills'
    Entertainment = 'Entertainment'
    Health = 'Health'
    Other = 'Other'

class Tracker(BaseModel):

    merchant_name:str
    amount:float
    date_time: datetime = Field(default_factory=lambda: datetime.now(IST))
    category:CategoryEnum

class TrackerUpdate(BaseModel):
    merchant_name: Optional[str] = None
    amount: Optional[float] = None
    date_time: Optional[datetime] = None
    category: Optional[CategoryEnum] = None
