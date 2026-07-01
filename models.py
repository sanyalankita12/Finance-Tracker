from sqlalchemy import Column,Integer,Float,String,DateTime,Enum
from database import Base


class Tracker(Base):
    __tablename__='tracker'

    id=Column(Integer,primary_key=True,index=True)
    date_time=Column(DateTime)
    merchant_name=Column(String)
    amount=Column(Float)
    category=Column(Enum('Food', 'Grocery', 'Transport','Shopping','Bills','Entertainment','Health','Other', name='category_enum'), default='Other')



