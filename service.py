from fastapi import HTTPException, Depends, status, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session
from models import Teams
from sqlalchemy import desc, asc

def get_all_team(db: Session):
    return db.query(Teams).all()

def get_one_team(team_id: int, db: Session):
    return db.query(Teams).filter(Teams.id == team_id).first()

def search_by_group_name(keyword: str, db: Session):
    return db.query(Teams).filter(Teams.group_name.contains(keyword)).all()

def soft_by_points(direction: str, db: Session):
    if direction == "desc":
        return db.query(Teams).order_by(desc(Teams.points)).all()
    elif direction == "asc":
        return db.query(Teams).order_by(asc(Teams.points)).all()
    
    return db.query(Teams).order_by(desc(Teams.points)).all()