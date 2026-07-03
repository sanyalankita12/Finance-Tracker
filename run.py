#To run: uvicorn run:app --host 127.0.0.1 --port 8001 --reload
from fastapi import FastAPI,Depends,Request
from sqlalchemy.orm import Session
import auth
import schemas
from database import session,engine,get_db
import models
import database
from sqlalchemy import extract
from schemas import TrackerUpdate
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from datetime import datetime
import traceback

app=FastAPI()

database.Base.metadata.create_all(bind=engine)


@app.get("/")
def display_tracker(db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).all()
    return db_tracker


@app.post("/add")
def add_expense(tracker:schemas.Tracker,db:Session=Depends(get_db)):
    db.add(models.Tracker(**tracker.model_dump()))
    db.commit()
    return "Amount added successfully"

@app.get("/monthly_details")
def monthly_details(month:int,year:int,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(
        extract('month', models.Tracker.date_time) == month,
        extract('year', models.Tracker.date_time) == year
    ).all()
    total = sum([tracker.amount for tracker in db_tracker])
    return {"total": total, "expenses": db_tracker}

@app.delete("/tracker/{id}")
def delete_expense(id:int,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(models.Tracker.id==id).first()
    if db_tracker:
        db.delete(db_tracker)
        db.commit()
        return "Expense deleted successfully"
    else:
        return "Expense not found"

@app.put("/tracker/{id}")
def update(id:int,tracker:TrackerUpdate,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(models.Tracker.id==id).first()
    if db_tracker:
        if tracker.merchant_name is not None:
            db_tracker.merchant_name = tracker.merchant_name
        if tracker.amount is not None:
            db_tracker.amount=tracker.amount
        if tracker.date_time is not None:
            db_tracker.date_time=tracker.date_time
        if tracker.category is not None:
            db_tracker.category=tracker.category
        db.commit()
        return  "Expense updated successfully"
    else:
        return "Expense not found"

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": "Kindly select from the given category"},
    )

@app.get("/yearly_details")
def yearly_details(year:int,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(
        extract('year',models.Tracker.date_time) == year,
    ).all()
    total = sum([tracker.amount for tracker in db_tracker])
    return {"total": total, "expenses": db_tracker}

@app.get("/range")
def expenses_by_range(start_date:datetime,end_date:datetime,db:Session=Depends(get_db)):
    db_tracker=db.query(models.Tracker).filter(
        models.Tracker.date_time.between(start_date, end_date)
    ).all()
    total = sum([tracker.amount for tracker in db_tracker])
    return {"total": total, "expenses": db_tracker}

@app.post("/register")
def register_user(user:schemas.User, db : Session=Depends(get_db)):
    db_user=db.query(models.User).filter(user.username == models.User.username).first()
    if db_user:
        return {"message": "User already exists"}
    else:
        db.add(models.User(username=user.username,password=auth.hash_password(user.password)))
        db.commit()
        return {"message": "User created successfully"}

