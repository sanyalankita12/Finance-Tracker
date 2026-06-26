#To run: uvicorn run:app --host 127.0.0.1 --port 8000 --reload

from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
import schemas
from database import session,engine,get_db
import models
import database
from sqlalchemy import extract

app=FastAPI()

database.Base.metadata.create_all(bind=engine)

@app.post("/tracker")
def add_expense(tracker:schemas.Tracker,db:Session=Depends(get_db)):
    db.add(models.Tracker(**tracker.model_dump()))
    db.commit()
    return "Amount added successfully"

@app.get("/tracker")
def display_tracker(db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).all()
    return db_tracker


@app.get("/summary")
def search(month:int,year:int,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(
        extract('month', models.Tracker.date_time) == month,
        extract('year', models.Tracker.date_time) == year
    ).all()
    total=sum([tracker.amount for tracker in db_tracker])
    return total

@app.get("/monthly_details")
def monthly_details(month:int,year:int,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(
        extract('month', models.Tracker.date_time) == month,
        extract('year', models.Tracker.date_time) == year
    ).all()
    return db_tracker