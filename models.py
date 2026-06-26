from sqlalchemy import Column,Integer,Float,String,DateTime
from database import Base

class Tracker(Base):
    __tablename__='Tracker'

    id=Column(Integer,primary_key=True,index=True)
    date_time=Column(DateTime)
    merchant_name=Column(String)
    amount=Column(Float)


