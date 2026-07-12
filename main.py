from fastapi import FastAPI, HTTPException, Depends, status, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import service
from models import Teams


app = FastAPI()

Base.metadata.create_all(bind=engine)

class TeamSchema(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int

# test api
@app.get("/")
def test_connect():
    return {
        "message": "api đang chạy"
    }

# lấy tất cả
@app.get("/teams")
def get_teams(db: Session = Depends(get_db)):
    teams = service.get_all_team(db)

    return {
        "message": "lấy danh sách đội tuyển thành công",
        "data": teams
    }

# tìm kiếm
@app.get("/teams/search")
def search_team(keyword: str, db: Session = Depends(get_db)):
    found_team = service.search_by_group_name(keyword, db)

    return{
        "message": "tìm kiếm thành công",
        "data": found_team
    }

# thêm
@app.post("/teams")
def add_team(team: TeamSchema, db: Session = Depends(get_db)):
    new_team = Teams(
        country_name = team.country_name,
        coach_name = team.coach_name,
        group_name = team.group_name,
        points = team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return{
        "message": "thêm thành công",
        "data": new_team
    }

# sắp xếp
@app.get("/teams/sort")
def soft_team(direction: str = Query(default="desc", description= "nhập asc để xếp tăng dần, desc để giảm dần"), db: Session = Depends(get_db)):
    
    direction = direction.lower()
    
    soft = service.soft_by_points(direction, db)

    return  {
        "message": "sắp xếp theo điểm thành công",
        "data": soft
    }


# lấy chi tiết
@app.get("/teams/{team_id}")
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = service.get_one_team(team_id, db)

    if team is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy đội tuyển"
        )
    
    return {
        "message": "lấy đội tuyển thành công",
        "data": team
    }

# cập nhật
@app.put("/teams/{team_id}")
def update_team(team_id: int, update_team: TeamSchema, db: Session = Depends(get_db)):
    team = service.get_one_team(team_id, db)

    if team is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy đội để cập nhật"
        )
    
    team.country_name = update_team.country_name
    team.coach_name = update_team.coach_name
    team.group_name = update_team.group_name
    team.points = update_team.points

    db.commit()
    db.refresh(team)

    return {
        "message": "cập nhật thành công",
        "data": team
    }

# xóa
@app.delete("/teams/{team_id}")
def del_team(team_id: int, db: Session = Depends(get_db)):
    team = service.get_one_team(team_id, db)

    if team is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy đội để xóa"
        )

    db.delete(team)
    db.commit()

    return {
        "message": "xóa thành công",
        "data": team
    }
